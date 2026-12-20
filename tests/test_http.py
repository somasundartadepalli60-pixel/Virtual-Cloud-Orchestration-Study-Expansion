import unittest, tempfile, threading, json
from pathlib import Path
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError
from http.cookiejar import CookieJar
from http.server import ThreadingHTTPServer
import app

class HttpTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.old=app.DB
        app.DB=Path(self.temp.name)/'test.sqlite3'
        self.server=ThreadingHTTPServer(('127.0.0.1',0),app.Handler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
        self.base=f'http://127.0.0.1:{self.server.server_port}'
        self.client=build_opener(HTTPCookieProcessor(CookieJar()))
    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
        app.DB=self.old
        self.temp.cleanup()
    def call(self,path,method='GET',data=None,client=None,headers=None):
        req=Request(self.base+path,data=json.dumps(data).encode() if data is not None else None,method=method,headers={'Content-Type':'application/json',**(headers or {})})
        try:
            response=(client or self.client).open(req,timeout=5)
        except HTTPError as error:
            response=error
        with response:
            return response.code,response.headers,response.read()
    def test_workflow(self):
        for path in ('/','/app.js','/style.css'):
            status,headers,body=self.call(path)
            self.assertEqual(status,200)
            self.assertTrue(body)
            self.assertIn('Content-Security-Policy',headers)
        self.assertEqual(self.call('/api/run','POST',{})[0],200)
        rows=json.loads(self.call('/api/history')[2])
        self.assertEqual(len(rows),1)
        path='/api/history/'+str(rows[0]['id'])
        self.assertEqual(self.call(path)[0],200)
        other=build_opener(HTTPCookieProcessor(CookieJar()))
        self.assertEqual(self.call(path,client=other)[0],404)
        self.assertEqual(self.call(path,'DELETE',client=other)[0],404)
        self.assertEqual(self.call(path,'DELETE')[0],200)
        self.assertEqual(self.call(path)[0],404)
        self.assertEqual(self.call('/api/compare','POST',{})[0],200)
    def test_rejections(self):
        self.assertEqual(self.call('/api/run','POST',{'hosts':0})[0],400)
        self.assertEqual(self.call('/api/run','POST',{},headers={'Origin':'https://example.invalid'})[0],403)
        self.assertEqual(self.call('/api/run','POST',{},headers={'Content-Type':'text/plain'})[0],415)
        self.assertEqual(self.call('/api/run','POST',{'x':'x'*17000})[0],413)

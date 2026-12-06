const http=require('http'),fs=require('fs'),path=require('path');const log=[];
http.createServer((q,s)=>{if(q.method==='POST'){let b='';q.on('data',d=>b+=d);q.on('end',()=>{log.push(b);fs.writeFileSync('posts.log',log.join('\n-----\n'));s.setHeader('content-type','application/json');s.end('{"success":true,"data":{"id":1}}')});return}
let p=path.join('site',decodeURIComponent(q.url.split('?')[0]));if(fs.existsSync(p)&&fs.statSync(p).isDirectory())p=path.join(p,'index.html');
if(!fs.existsSync(p)){s.statusCode=404;return s.end()}s.setHeader('content-type',p.endsWith('.js')?'text/javascript':p.endsWith('.css')?'text/css':'text/html');fs.createReadStream(p).pipe(s)}).listen(8766);

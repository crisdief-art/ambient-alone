import {open,get} from './shot.mjs';import {spawn} from 'child_process';import fs from 'fs';
const a=+process.argv[2],z=+process.argv[3],out=process.argv[4];const[b,p]=await open('x');
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',out+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=a;i<z;i++){const d=await get(p,i);if(!f.stdin.write(d))await new Promise(r=>f.stdin.once('drain',r));if(i%24==0)fs.writeFileSync(out+'.prog',''+i)}
f.stdin.end();await new Promise(r=>f.on('close',r));await b.close();fs.renameSync(out+'.tmp.mp4',out);

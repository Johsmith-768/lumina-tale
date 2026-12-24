// Firebase rules check without a server: npm i targaryen; node tests/rules_test.js (run where node_modules/targaryen is, path to the rules as argument)
const T=require('targaryen'),fs=require('fs'),R=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const now=Date.now(),A={uid:'uA'},B={uid:'uB'},O={uid:'uOwner'},peer=u=>({by:u,g:1,t:now,p:{x:'5'}});
const D={config:{owner:'uOwner'},rooms:{'lf-1-field':{pA:peer('uA'),pB:peer('uB')}},data:{users:{uA:{s0:{v:'{}',t:now}},uB:{s0:{v:'{}',t:now}}}},gm:{state:{v:'{}',t:now}},bans:{list:{v:'{}',t:now}}};
const db=T.database(R,D);let ok=0,n=0;const c=(l,want,r)=>{n++;if(r.allowed===want)ok++;else console.log('FAIL',l,'want',want,'got',r.allowed)};
const rd=(u,p)=>db.as(u).read(p),wr=(u,p,v)=>db.as(u).write(p,v),up=(u,p,v)=>db.as(u).update(p,v),big=k=>'x'.repeat(k);
c('no login: cannot read rooms',false,rd(null,'/rooms/lf-1-field'));c('player reads a room',true,rd(A,'/rooms/lf-1-field'));c('nobody lists all rooms',false,rd(A,'/rooms'));
c('join a room',true,wr({uid:'uC'},'/rooms/lf-1-field/pC',{by:'uC',g:0,t:now}));c('join as someone else',false,wr({uid:'uC'},'/rooms/lf-1-field/pC',peer('uA')));
c('move self',true,up(A,'/rooms/lf-1-field/pA',{'p/x':'9','p/mb':big(6000)}));c('move another player',false,up(A,'/rooms/lf-1-field/pB',{'p/x':'9'}));c('remove another player',false,wr(A,'/rooms/lf-1-field/pB',null));c('leave',true,wr(A,'/rooms/lf-1-field/pA',null));
c('too big presence',false,up(A,'/rooms/lf-1-field/pA',{'p/x':big(7000)}));c('extra field',false,up(A,'/rooms/lf-1-field/pA',{hack:'1'}));c('odd room name',false,wr(A,'/rooms/zzz/pA',peer('uA')));
c('update after the server removed me is refused (the bridge sends the whole entry again)',false,up(A,'/rooms/lf-1-field/pGone',{'p/x':'1'}));
c('read own save',true,rd(A,'/data/users/uA'));c("read another's save",false,rd(A,'/data/users/uB'));c('write own save',true,wr(A,'/data/users/uA/s11',{v:big(200000),t:now}));for(const k of['gm','dead','stor'])c('write '+k,true,wr(A,'/data/users/uA/'+k,{v:'{}',t:now}));
c("write another's save",false,wr(A,'/data/users/uB/s0',{v:'{}',t:now}));c('huge save',false,wr(A,'/data/users/uA/s0',{v:big(300001),t:now}));c('unknown document',false,wr(A,'/data/users/uA/junk',{v:'{}',t:now}));c('delete own save',true,wr(A,'/data/users/uA/s0',null));c('nobody lists all users',false,rd(A,'/data/users'));
c('player reads GM events',true,rd(A,'/gm/state'));c('player writes GM events',false,wr(A,'/gm/state',{v:'{}',t:now}));c('owner writes GM events',true,wr(O,'/gm/state',{v:'{}',t:now}));c('player edits bans',false,wr(A,'/bans/list',{v:'{}',t:now}));c('owner edits bans',true,wr(O,'/bans/list',{v:'{}',t:now}));
c('player makes himself owner',false,wr(A,'/config/owner','uA'));c('owner id is readable',true,rd(A,'/config/owner'));c('anything else',false,wr(A,'/foo',1));
const d0=T.database(R,Object.assign({},D,{config:null}));n++;d0.as(A).write('/gm/state',{v:'{}',t:now}).allowed?console.log('FAIL no owner set'):ok++;
console.log(ok+'/'+n);

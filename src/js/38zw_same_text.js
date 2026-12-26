/* ===== v0.9.9948 writing the same text again is skipped =====
   The bars and buttons are filled in several times a second, mostly with what already stands there. For the browser each write was a new text: new layout, new paint, a new upload to the graphics chip. */
{const P=Node.prototype,D=Object.getOwnPropertyDescriptor(P,'textContent');Object.defineProperty(P,'textContent',{get:D.get,set(v){if(this.nodeType===1){const f=this.firstChild,s=v==null?'':String(v);if(f?(f.nodeType===3&&!f.nextSibling&&f.data===s&&s!==''):s==='')return}D.set.call(this,v)},configurable:true,enumerable:true});
 const H=HTMLElement.prototype,E=Object.getOwnPropertyDescriptor(H,'hidden');if(E&&E.set)Object.defineProperty(H,'hidden',{get:E.get,set(v){if(v===true?this.getAttribute('hidden')==='':v===false&&!this.hasAttribute('hidden'))return;E.set.call(this,v)},configurable:true,enumerable:true})}
/* the HP and SP bars slide behind their frame instead of changing width: the look is the same, and the page is not laid out again on every frame of the slide */
function barT(e,p){const v='translateX('+(cl(p||0,0,1)*100-100).toFixed(2)+'%)';if(e._b!==v){e._b=v;e.style.transform=v}}

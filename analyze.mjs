export function analyze(d){
 if(!d||typeof d!=='object'||Array.isArray(d)||!['output','duration','fallback'].some(k=>Object.hasOwn(d,k)))throw Error('Expected example fields');
 const {output=null,duration=null,fallback=null}=d;
 if(output!==null&&(!Number.isSafeInteger(output)||output<0))throw Error('Invalid count');
 for(const x of [duration,fallback])if(x!==null&&(!Number.isFinite(x)||x<0))throw Error('Invalid duration');
 const before={count:output?output+' out':null,ms:duration||fallback};
 const after={count:output===null?null:output+' out',ms:duration??fallback};
 return {before,after,changed:[...Object.keys(after)].filter(k=>before[k]!==after[k])};
}

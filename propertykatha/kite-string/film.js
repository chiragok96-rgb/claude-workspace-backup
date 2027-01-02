// the per-film numbers, shared by the pages and the scripts (film.json, written by retime.py)
export const FJ=await (await fetch('film.json')).json();
export const T=(i,u)=>{const [s,e]=FJ.L[i];return s+(e-s)*u};            // a fraction of a line
export const X=(i,w,d=0)=>{const q=FJ.X[i][w];if(q===undefined)throw new Error('no word '+i+' '+w);return q+d}; // the second a word is spoken

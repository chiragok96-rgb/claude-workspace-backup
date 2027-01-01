// the per-film numbers, shared by the pages and the scripts (film.json)
export const FJ=await (await fetch('film.json')).json();

// T(line, fraction): the moment in seconds. Lines with anchors in film.json (A) bend so each action falls on its word.
export function T(i,u){const A=FJ.A&&FJ.A[i],[s,e]=FJ.L[i];if(!A)return s+(e-s)*u;const n=A.length;if(u<=A[0][0])return A[0][1]+(u-A[0][0])*(e-s);if(u>=A[n-1][0])return A[n-1][1]+(u-A[n-1][0])*(e-s);let k=0;while(u>A[k+1][0])k++;const [a,x]=A[k],[b,y]=A[k+1];return x+(y-x)*(u-a)/(b-a)}

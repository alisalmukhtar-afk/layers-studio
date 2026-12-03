// Night 911: two frames rendered offline in Blender Cycles (a black 992 Turbo S on a wet street at night, front
// three-quarter for the first monitor, the rear and its light bar for the second), brought to life by one small
// shader: rain with ripples in the puddles, the tail-light signature, a neon that sometimes fails, film grain and a slow breath of zoom.
// Masks rendered with the frames say where the paint (R), the street (G) and the lamps (B) are.

const VS = `#version 300 es
in vec2 p; out vec2 vUv;
void main() { vUv = p * .5 + .5; gl_Position = vec4(p, 0., 1.); }`;

const FS = `#version 300 es
precision highp float;
uniform sampler2D uImg, uMask;
uniform vec2 uRes, uOrg;
uniform float uIA, uHz, uT, uZoom, uSig, uFlick, uRain, uRear;
in vec2 vUv; out vec4 o;
float h21(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float lum(vec3 c) { return dot(c, vec3(.2126, .7152, .0722)); }
// rain: tall cells, one streak in some of them, slanted, falling
float rain(vec2 q, float sc, float sp, float t) {
  vec2 p = q * vec2(sc, sc * .16);
  p.y -= t * sp; p.x += p.y * .55 / sc * 1.6;
  vec2 c = floor(p), f = fract(p);
  float h = h21(c);
  float x = .15 + .7 * fract(h * 17.3);
  float d = abs(f.x - x);
  return step(.62, h) * smoothstep(.06, .0, d) * smoothstep(.0, .3, f.y) * smoothstep(1., .5, f.y);
}
// ripples: rings laid on the ground plane, so they are wide up close and thin slivers toward the horizon.
// q is image uv (y down), hz where the street meets the horizon. Two offset layers hide the cell grid.
float ripLayer(vec2 g, float t, float sd) {
  vec2 c = floor(g), f = fract(g) - .5;
  float h = h21(c + sd);
  float life = fract(t * (.35 + .3 * fract(h * 13.1)) + h * 9.7);   // each drop has its own beat
  vec2 ctr = (vec2(fract(h * 31.7), fract(h * 57.3)) - .5) * .5;
  float d = length(f - ctr), r = life * .4;
  float w = max(fwidth(d) * 1.2, .018);
  return smoothstep(w, 0., abs(d - r)) * pow(1. - life, 2.2) * step(.88, h);
}
float ripple(vec2 q, float hz, float t) {
  float dy = q.y - hz; if (dy <= .015) return 0.;
  float z = 1. / dy;                                   // depth along the ground
  vec2 g = vec2((q.x - .5) * z * 5.5, z * 8.);   // flat ellipses, as seen from a low camera
  float r = ripLayer(g, t, 3.1) + ripLayer(g * 1.37 + 11.3, t * 1.13, 7.7);
  return r * smoothstep(.015, .09, dy);                // fade out before they alias at the horizon
}
void main() {
  vec2 px = gl_FragCoord.xy - uOrg;
  vec2 s = px / uRes; s.y = 1. - s.y;                 // screen uv, y down
  // cover-fit the frame, zooming gently about the car
  float va = uRes.x / uRes.y;
  vec2 uv = s - .5;
  if (va > uIA) uv.y *= uIA / va; else uv.x *= va / uIA;
  vec2 foc = uRear > .5 ? vec2(-.08, .06) : vec2(.1, .04);
  uv = (uv - foc) / uZoom + foc + .5;
  vec4 m = texture(uMask, uv);
  float paint = m.r, street = m.g, lamp = m.b;
  // ripples bend what the puddles reflect
  float rp = ripple(uv, uHz, uT) * street * uRain;
  vec3 c = texture(uImg, uv + vec2(0., rp * .003)).rgb;
  vec3 glow = textureLod(uImg, uv, 5.).rgb;          // what light is around this spot
  float gl = lum(glow);
  // ripples only show where the puddle has something to reflect
  float lit = lum(c); c += rp * (smoothstep(.06, .45, lit) * .7 + gl * .4) * vec3(.95, .97, 1.);
  // tail-light / day-running-light signature: a bright pass along the lamps, then a slow breath
  float sig = uSig >= 0. ? exp(-pow((uv.x - mix(-.1, 1.1, uSig)) / .06, 2.)) : 0.;
  c += lamp * c * (sig * 1.6 + .05 * sin(uT * .9));
  // the neon over the street sometimes fails for a moment
  float mag = clamp((c.r + c.b) * .5 - c.g * 1.25, 0., 1.);
  c *= 1. - mag * uFlick * .8;
  // rain in front of everything, lit by whatever is behind it
  float r = rain(s, 140., 1.9, uT) * .55 + rain(s + 7.3, 80., 1.35, uT) * .8 + rain(s + 3.1, 42., .95, uT) * .5;
  c += r * uRain * (.018 + gl * .32) * vec3(.85, .9, 1.);
  // grain, so it reads as a photograph
  c += (h21(px + fract(uT * 7.13) * 91.) - .5) * .022;
  o = vec4(c, 1.);
}`;

export function createNight(canvas, frames) {
  const gl = canvas.getContext('webgl2', { antialias: false, alpha: false, preserveDrawingBuffer: false, powerPreference: 'low-power' });
  if (!gl) throw new Error('webgl2');
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr));
  gl.useProgram(pr);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  const U = {}; for (const n of ['uImg', 'uMask', 'uRes', 'uOrg', 'uIA', 'uHz', 'uT', 'uZoom', 'uSig', 'uFlick', 'uRain', 'uRear']) U[n] = gl.getUniformLocation(pr, n);
  const tex = (img, mip) => {
    const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img);
    if (mip) gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    return t;
  };
  const F = frames.map(f => ({ img: tex(f.img, true), mask: tex(f.mask, false), ia: f.img.width / f.img.height, rear: f.rear ? 1 : 0, hz: f.hz || horizon(f.mask) }));
  gl.uniform1i(U.uImg, 0); gl.uniform1i(U.uMask, 1);

  // events: each view runs its own little timetable so the two monitors never move in lockstep
  const ev = F.map((_, i) => ({ sig: { at: 1.2 + i * .6, dur: 1.8 }, flick: { at: 9 + i * 13, dur: .5 } }));
  const prog = (e, t) => (t >= e.at && t < e.at + e.dur) ? (t - e.at) / e.dur : -1;
  function schedule(e, t) {
    if (t > e.sig.at + e.sig.dur) e.sig.at = t + 150 + Math.random() * 90;
    if (t > e.flick.at + e.flick.dur) { e.flick.at = t + 18 + Math.random() * 40; e.flick.dur = .2 + Math.random() * .6; }
  }
  const flicker = (e, t) => { const p = prog(e.flick, t); if (p < 0) return 0; const q = Math.sin(p * 40) * Math.sin(p * 17.3 + 1.7); return q > .1 ? 1 : q > -.3 ? .4 : 0; };

  let rainAmt = 1;
  return {
    rain(v) { rainAmt = v; },
    // views: [{ x, y, w, h, frame }] in canvas pixels, y from the top
    render(t, views) {
      for (const v of views) {
        const f = F[v.frame % F.length], e = ev[v.frame % ev.length]; schedule(e, t);
        const y = canvas.height - v.y - v.h;
        gl.viewport(v.x, y, v.w, v.h);
        gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, f.img);
        gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, f.mask);
        gl.uniform2f(U.uRes, v.w, v.h); gl.uniform2f(U.uOrg, v.x, y); gl.uniform1f(U.uIA, f.ia); gl.uniform1f(U.uHz, f.hz); gl.uniform1f(U.uRear, f.rear);
        gl.uniform1f(U.uT, t % 3600); gl.uniform1f(U.uZoom, 1.012 + .012 * Math.sin(t * 2 * Math.PI / 56 + v.frame));
        gl.uniform1f(U.uSig, prog(e.sig, t)); gl.uniform1f(U.uFlick, flicker(e, t)); gl.uniform1f(U.uRain, rainAmt);
        gl.drawArrays(gl.TRIANGLES, 0, 3);
      }
    },
  };
}

// where the street meets the horizon: the highest row where the mask turns to street at either edge
function horizon(mask) {
  const w = 64, h = 200, c = new OffscreenCanvas(w, h).getContext('2d');
  c.drawImage(mask, 0, 0, w, h);
  const d = c.getImageData(0, 0, w, h).data;
  for (let y = 0; y < h; y++) for (const x of [1, w - 2]) { const i = (y * w + x) * 4; if (d[i + 1] > 128) return y / h; }
  return .5;
}

export const loadImage = src => new Promise((res, rej) => { const i = new Image(); i.onload = () => res(i); i.onerror = rej; i.src = src; });

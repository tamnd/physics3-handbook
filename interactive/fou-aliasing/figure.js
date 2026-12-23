/* M2, chapter 9, fig:fou-aliasing. A tone cos(2 pi f t) sampled every 2.5 ms (f_s = 400 Hz). Its samples are the
   samples of the cosine at the alias frequency f_a = |f - f_s round(f/f_s)| (@eq:fou-alias). (a) 0 to 20 ms: the
   tone (grey) when f_a differs from f, the sine at f_a (accent) and the 9 samples. (b) f_a against f from 0 to
   800 Hz: the line that folds back at f_s/2 = 200 Hz (grey) and the live tone (accent dot). At the start value,
   300 Hz, the picture is the still picture, figs/M2/m2-09-aliasing.py. The names of the two curves of (a) stand at
   their right ends in the margin, at least 12 px apart. */
phbFigure("fou-aliasing", (function () {
  var FS = 400, W = 340, H = 256;
  var X0 = 30, XT = 12.4, YA = 58, AMP = 32;          // (a): px per ms, the middle line and the amplitude
  var XF = 0.31, YB = 236, YF = 0.45;                 // (b): px per Hz across and up

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s, rest) {
    return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">' + (rest || "\u200b") + "</tspan>";
  }
  function TX(ms) { return X0 + XT * ms; }
  function TY(x) { return YA - AMP * x; }
  function FX(hz) { return X0 + XF * hz; }
  function FY(hz) { return YB - YF * hz; }
  function wave(c, hz) {
    var pts = [], k;
    for (k = 0; k <= 640; k++) {
      var ms = 20 * k / 640;
      pts.push(f(TX(ms)) + "," + f(TY(Math.cos(2 * Math.PI * hz * ms / 1000))));
    }
    return '<polyline class="' + c + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fa = Math.abs(v.f - FS * Math.round(v.f / FS)), say;
      say = fa === 0 ? "zero" : v.f < FS / 2 ? "below" : v.f === FS / 2 ? "nyq" : "above";
      return { f: v.f, fa: fa, spc: FS / v.f, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // (a) the axes: t from 0 to 20 ms under the curves, x from -1 to 1
      out.push(tx("num", 4, 12, "(a)", "start"));
      for (k = 0; k <= 20; k += 5) out.push(tx("num", TX(k), YA + 52, String(k)));
      [-1, 0, 1].forEach(function (y) { out.push(tx("num", X0 - 5, TY(y) + 3.5, t.num(y, 0), "end")); });
      out.push(ln("grid", TX(0), TY(0), TX(20), TY(0)));
      out.push(ln("axis", TX(0), YA + 40, TX(20), YA + 40), ln("axis", TX(0), YA + 40, TX(0), TY(1.1)));
      out.push(tx("lab", X0 + 5, 14, IT("x"), "start"));
      out.push(tx("lab", W - 4, YA + 52, IT("t") + " (ms)", "end"));
      // the tone (grey) when it is not the sine the samples show, then the sine at f_a and the samples
      var two = m.fa !== v.f;
      if (two) out.push(wave("muted", v.f));
      out.push(wave("path", m.fa));
      for (k = 0; k <= 8; k++) {
        out.push('<circle class="dot" cx="' + f(TX(2.5 * k)) + '" cy="' + f(TY(Math.cos(2 * Math.PI * v.f * k / FS))) +
          '" r="2.6"/>');
      }
      // the names at the right ends: both curves end on the last sample, so the accent name goes over the grey one
      var ye = TY(Math.cos(2 * Math.PI * v.f * 8 / FS)), ya = ye + 3.5, yg;
      if (two) {
        ya = Math.max(20, Math.min(ye - 3, TY(-1) - 9));
        yg = ya + 13;
      }
      out.push(tx("num a", TX(20) + 6, ya, t.num(m.fa, 0) + " Hz", "start"));
      if (two) out.push(tx("num", TX(20) + 6, yg, t.num(v.f, 0) + " Hz", "start"));
      // (b) f_a against f, the line of f_s/2 and the live tone
      out.push(tx("num", 4, 136, "(b)", "start"));
      for (k = 0; k <= 800; k += 200) out.push(tx("num", FX(k), YB + 12, String(k)));
      [0, 100, 200].forEach(function (y) { out.push(tx("num", X0 - 5, FY(y) + 3.5, String(y), "end")); });
      out.push(ln("axis", FX(0), YB, FX(800), YB), ln("axis", FX(0), YB, FX(0), FY(232)));
      out.push(tx("lab", X0 + 5, 138, IT("f") + sub(t.lang === "vi" ? "thấy" : "seen", " (Hz)"), "start"));
      out.push(tx("lab", W - 4, YB + 12, IT("f") + " (Hz)", "end"));
      out.push(ln("ref", FX(0), FY(200), FX(800), FY(200)));
      out.push(tx("num", FX(800) + 6, FY(200) + 3.5, IT("f") + sub("s", "/2"), "start"));
      out.push('<polyline class="muted" points="' + [0, 200, 400, 600, 800].map(function (hz, i) {
        return f(FX(hz)) + "," + f(FY(i % 2 ? 200 : 0));
      }).join(" ") + '"/>');
      out.push(ln("ref", FX(v.f), YB, FX(v.f), FY(m.fa)));
      out.push('<circle class="dot-a" cx="' + f(FX(v.f)) + '" cy="' + f(FY(m.fa)) + '" r="3.4"/>');
      return out.join("");
    },
  };
})());

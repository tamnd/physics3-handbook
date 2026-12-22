/* F2, chapter 2, fig:ins-sampled-peak. A sine cos(2 pi t/T) with T = 0.81 s and its true peak at t = 0, sampled at
   the rate fs, at the times (phi + k) dt with dt = 1/fs and the phase phi (a fraction of dt, from 0 to 1). With no
   noise the largest sample is the one nearest the peak: at phi dt when phi <= 1/2, else at (phi - 1) dt. Its time is
   the error of the peak time, between -dt/2 and +dt/2. (a) The signal from -0.1 s to +0.1 s about the peak, the
   samples, and the largest one marked. (b) The error against the phase: a sawtooth between -dt/2 and +dt/2, with a
   dot at the phase of the slider. At the start, 50 Hz and phi = 0.3, the largest sample lies 6 ms after the peak, as in
   the still picture figs/F2/f2-02-sampled-peak.py. */
phbFigure("peak-sampling", (function () {
  var W = 360, H = 300, T = 0.81, WIN = 0.1;
  var XL = 44, XR = 344;
  var TA = 30, BA = 140;                 // panel (a): the top and the bottom of the signal axis
  var TB = 190, BB = 270, EMAX = 55;     // panel (b): the error axis, -55 ms to +55 ms
  var LOA = 1 - 0.5 * Math.pow(2 * Math.PI * WIN / T, 2) * 1.15;   // the bottom of the signal axis
  function f(x) { return Number(x).toFixed(2); }
  function XA(tt) { return XL + (tt + WIN) / (2 * WIN) * (XR - XL); }
  function YA(y) { return BA - (y - LOA) / (1 - LOA) * (BA - TA - 10); }
  function XB(p) { return XL + p * (XR - XL); }
  function YB(e) { return (TB + BB) / 2 - e / EMAX * (BB - TB) / 2; }
  function sig(tt) { return Math.cos(2 * Math.PI * tt / T); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function err(fs, ph) { var dt = 1000 / fs; return ph <= 0.5 ? ph * dt : (ph - 1) * dt; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dt = 1000 / v.fs;
      return { dt: dt, err: err(v.fs, v.ph), a: dt / 2, say: "peak" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i, k, dt = 1 / v.fs;
      // panel (a): the signal near its peak, the samples and the largest one
      out.push(tx("lab", 8, 16, "(a) " + (vi ? "tín hiệu gần đỉnh, " : "the signal near its peak, ") +
        t.num(v.fs, 0) + " Hz", "start"));
      var pts = [];
      for (i = 0; i <= 200; i += 1) {
        var tt = -WIN + 2 * WIN * i / 200;
        pts.push(f(XA(tt)) + "," + f(YA(sig(tt))));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(ln("ref", XA(0), TA, XA(0), BA));
      out.push(tx("num", XA(0), TA - 3, vi ? "đỉnh thực" : "true peak"));
      var best = m.err / 1000;
      for (k = Math.ceil(-WIN / dt - v.ph); (v.ph + k) * dt <= WIN + 1e-12; k += 1) {
        var ts = (v.ph + k) * dt;
        if (ts < -WIN - 1e-12) continue;
        var top = Math.abs(ts - best) < 1e-9;
        out.push('<circle class="' + (top ? "dot-a" : "dot") + '" cx="' + f(XA(ts)) + '" cy="' + f(YA(sig(ts))) +
          '" r="' + (top ? 4 : 2.6) + '"/>');
      }
      out.push(ln("axis", XL, BA, XR, BA));
      for (i = -2; i <= 2; i += 1) {
        out.push(ln("tick", XA(i * 0.05), BA, XA(i * 0.05), BA + 4));
        out.push(tx("num", XA(i * 0.05), BA + 15, t.num(i * 0.05, 2)));
      }
      out.push(tx("num", XR, BA + 28, it("t") + " (s)", "end"));
      // panel (b): the error of the peak time against the phase
      out.push(tx("lab", 8, TB - 14, "(b) " + (vi ? "sai số của thời điểm đỉnh (ms)" : "the error of the peak time (ms)"),
        "start"));
      out.push(ln("axis", XL, YB(0), XR, YB(0)), ln("axis", XL, BB, XL, TB));
      out.push(ln("ref", XL, YB(m.a), XR, YB(m.a)), ln("ref", XL, YB(-m.a), XR, YB(-m.a)));
      out.push(tx("num", XL - 4, YB(m.a) + 3.5, "+" + it("Δt") + "/2", "end"));
      out.push(tx("num", XL - 4, YB(-m.a) + 3.5, "−" + it("Δt") + "/2", "end"));
      out.push(ln("path", XB(0), YB(0), XB(0.5), YB(m.a)), ln("path", XB(0.5), YB(-m.a), XB(1), YB(0)));
      for (i = 0; i <= 4; i += 1) {
        out.push(ln("tick", XB(i / 4), YB(0), XB(i / 4), YB(0) + 4));
        out.push(tx("num", XB(i / 4), BB + 14, t.num(i / 4, 2)));
      }
      out.push(tx("num", XR, H - 4, (vi ? "pha của các mẫu, theo " : "phase of the samples, in units of ") +
        it("Δt"), "end"));
      out.push('<circle class="dot-a" cx="' + f(XB(v.ph)) + '" cy="' + f(YB(m.err)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());

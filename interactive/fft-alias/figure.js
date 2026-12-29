/* Chapter 10, fig:fft-alias. A sine sin(2 pi f t) sampled at the rate fs, as Example_alias of examples/F5/fft
   (sec:fft-sampling). The sliders set f from 0.1 to 20 Hz in steps of 0.1 and fs from 2 to 20 Hz in steps of 0.5.
   Above, one second of the sine (thin), its samples at t = j/fs (dots) and the sine of the frequency f - m fs, m the
   whole number nearest f/fs, which passes through the same samples (accent). Below, the frequency shown,
   |f - m fs| (eq:fft-alias), against f from 0 to 20 Hz, with the present f as a dot and the Nyquist frequency fs/2
   dashed. */
phbFigure("fft-alias", (function () {
  var W = 400, H = 300, X0 = 34, X1 = 386, YT = 72, AT = 34, YB = 258, SB = 8.5;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function ptx(t) { return X0 + (X1 - X0) * t; }
  function pfx(v) { return X0 + (X1 - X0) * v / 20; }
  function pfy(v) { return YB - SB * v; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var fr = Math.round(10 * Math.max(0.1, Math.min(20, Number(v.f)))) / 10,
        fs = Math.round(2 * Math.max(2, Math.min(20, Number(v.fs)))) / 2,
        m = Math.round(fr / fs), r = 2 * fr / fs, shown = fr - m * fs;
      return { f: fr, fs: fs, m: m, shown: shown, alias: Math.abs(shown), nyquist: fs / 2,
        say: Math.abs(r - Math.round(r)) < 1e-9 ? "zero" : m === 0 ? "true" : "folded" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts = [], alt = [], i, s, j, x, k, zig = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 16, vi ? "Một giây của sóng sin và các mẫu của nó" :
        "One second of the sine and its samples", "start"));
      out.push(ln("muted", X0, YT, X1, YT));
      out.push(ln("tick", X0, YT - AT - 4, X0, YT + AT + 4));
      for (s = 0; s <= 4; s++) {
        out.push(ln("tick", ptx(s / 4), YT - 3, ptx(s / 4), YT + 3));
      }
      out.push(tx("num", ptx(1), YT + AT + 14, t.num(1, 0) + " s"));
      out.push(tx("num", X0 - 4, YT + AT + 14, "0", "end"));
      for (i = 0; i <= 1000; i++) {
        s = i / 1000;
        pts.push(f(ptx(s)) + "," + f(YT - AT * Math.sin(2 * Math.PI * m.f * s)));
        alt.push(f(ptx(s)) + "," + f(YT - AT * Math.sin(2 * Math.PI * m.shown * s)));
      }
      out.push('<polyline class="muted" points="' + pts.join(" ") + '"/>');
      out.push('<polyline class="path" points="' + alt.join(" ") + '"/>');
      for (j = 0; j / m.fs <= 1 + 1e-9; j++) {
        s = j / m.fs;
        out.push('<circle class="dot" cx="' + f(ptx(s)) + '" cy="' + f(YT - AT * Math.sin(2 * Math.PI * m.f * s)) +
          '" r="2.6"/>');
      }
      out.push(tx("num", 8, 136, it("f") + " = " + t.num(m.f, 1) + " Hz,   " + it("f") + sub("s") + " = " +
        t.num(m.fs, 1) + " Hz,   " + (vi ? "hiện ra: " : "shown: ") + t.num(m.alias, 2) + " Hz", "start"));
      // the frequency shown against f
      out.push(ln("axis", X0, YB, X1 + 6, YB));
      out.push(ln("axis", X0, YB, X0, pfy(12.6)));
      for (k = 0; k <= 20; k += 4) {
        out.push(ln("tick", pfx(k), YB - 3, pfx(k), YB + 3));
        out.push(tx("num", pfx(k), YB + 14, t.num(k, 0)));
      }
      for (k = 0; k <= 10; k += 5) {
        out.push(ln("tick", X0 - 3, pfy(k), X0 + 3, pfy(k)));
        out.push(tx("num", X0 - 6, pfy(k) + 3, t.num(k, 0), "end"));
      }
      out.push(tx("lab", X1 + 8, YB + 4, it("f") + " (Hz)", "start"));
      out.push(tx("lab", X0 + 8, pfy(12.6) + 4, (vi ? "tần số hiện ra (Hz)" : "frequency shown (Hz)"), "start"));
      out.push(ln("ref", X0, pfy(m.nyquist), X1, pfy(m.nyquist)));
      out.push(tx("num", X1, pfy(m.nyquist) - 4, it("f") + sub("s") + "/2", "end"));
      for (k = 0; k * m.fs / 2 <= 20; k++) {
        x = k * m.fs / 2;
        zig.push(f(pfx(x)) + "," + f(pfy(k % 2 ? m.nyquist : 0)));
      }
      x = 20 - Math.round(20 / m.fs) * m.fs;
      zig.push(f(pfx(20)) + "," + f(pfy(Math.abs(x))));
      out.push('<polyline class="line" points="' + zig.join(" ") + '"/>');
      out.push('<circle class="dot-a" cx="' + f(pfx(m.f)) + '" cy="' + f(pfy(m.alias)) + '" r="3.6"/>');
      return out.join("");
    },
  };
})());

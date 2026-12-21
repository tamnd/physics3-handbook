/* M2, chapter 9, fig:fou-bursts. A burst of m cycles of sin(2 pi f0 t), f0 = 100 Hz, sampled at fs = 1000 Hz:
   l = 10 m samples, the length t_w = l/fs. Its spectrum is X(f) = (G(f - f0) - G(f + f0))/(2i) with the geometric
   sum G(nu) = sum_{n<l} e^{-2 pi i nu n/fs}, the same numbers as At of the program of sim:fou-fourier, divided by
   the value l/2 at f0. With a whole number of cycles the first zeros are at f0 +- 1/t_w exactly. Three rows, as in
   the still picture figs/M2/m2-09-bursts.py: 3 cycles (grey), the live burst (accent) and 30 cycles (grey); each
   row has the burst against t (left; the live one 1 px wide, so that its cycles show) and its spectrum from 0 to
   200 Hz (right), with dots on the axis at the first zeros. The name of each row stands over the right end of its
   time axis, clear of the bursts. */
phbFigure("fou-uncertainty", (function () {
  var W = 340, H = 206, F0 = 100, FS = 1000, REFS = [3, 0, 30];
  var TX0 = 12, TXS = 320, AMP = 16;                  // the time: px per s; the amplitude of a burst in px
  var SX0 = 178, SXS = 0.75, SH = 34;                 // the spectrum: px per Hz; the height of 1 in px

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function IT(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function TX(s) { return TX0 + TXS * s; }
  function SX(hz) { return SX0 + SXS * hz; }
  // the geometric sum G(nu) for l samples, as [re, im]
  function G(nu, l) {
    var th = 2 * Math.PI * nu / FS, s = Math.sin(th / 2);
    if (Math.abs(s) < 1e-12) return [l, 0];
    // (1 - e^{-i th l})/(1 - e^{-i th}) = e^{-i th (l-1)/2} sin(th l/2)/sin(th/2)
    var r = Math.sin(th * l / 2) / s, a = -th * (l - 1) / 2;
    return [r * Math.cos(a), r * Math.sin(a)];
  }
  function spec(hz, l) {
    var p = G(hz - F0, l), q = G(hz + F0, l);
    return Math.hypot(p[0] - q[0], p[1] - q[1]) / l;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = Math.round(v.m * FS / F0), tw = l / FS, dz = 1 / tw;
      return { tw: tw, dz: dz, prod: tw * dz, say: "burst" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      REFS.forEach(function (ref, i) {
        var live = ref === 0, cyc = live ? v.m : ref, l = Math.round(cyc * FS / F0), tw = l / FS;
        var yc = 40 + 58 * i, yb = yc + 19, c = live ? "path" : "muted";
        // the burst: the samples joined, as the still picture draws them
        out.push(ln("grid", TX(0), yc, TX(0.4), yc));
        var pts = [];
        for (k = 0; k <= l; k++) pts.push(f(TX(k / FS)) + "," + f(yc - AMP * Math.sin(2 * Math.PI * F0 * k / FS)));
        out.push('<polyline class="' + c + '"' + (live ? ' style="stroke-width:1"' : "") + ' points="' + pts.join(" ") +
          '"/>');
        var name = t.lang === "vi" ? cyc + " chu kì" : cyc + (cyc === 1 ? " cycle" : " cycles");
        out.push(tx(live ? "num a" : "num", TX(0.4), yc - AMP - 5, name, "end"));
        // the spectrum and its first zeros
        out.push(ln("axis", SX(0), yb, SX(200), yb));
        var sp = [];
        for (k = 0; k <= 800; k++) sp.push(f(SX(k / 4)) + "," + f(yb - SH * spec(k / 4, l)));
        out.push('<polyline class="' + c + '" points="' + sp.join(" ") + '"/>');
        [-1, 1].forEach(function (s) {
          var z = F0 + s / tw;
          if (z >= 0 && z <= 200) {
            out.push('<circle class="' + (live ? "dot-a" : "dot") + '" cx="' + f(SX(z)) + '" cy="' + f(yb) +
              '" r="' + (live ? 2.6 : 2) + '"/>');
          }
        });
      });
      // the axes under the last row
      var ya = 40 + 116 + AMP + 4;
      out.push(ln("axis", TX(0), ya, TX(0.4), ya));
      [0, 0.1, 0.2, 0.3, 0.4].forEach(function (s) { out.push(tx("num", TX(s), ya + 12, t.num(s, s ? 1 : 0))); });
      out.push(tx("lab", TX(0.4), ya + 26, IT("t") + " (s)", "end"));
      [0, 50, 100, 150, 200].forEach(function (hz) { out.push(tx("num", SX(hz), 40 + 116 + 19 + 12, String(hz))); });
      out.push(tx("lab", SX(200), ya + 26, IT("f") + " (Hz)", "end"));
      out.push(tx("num", TX(0), 12, t.lang === "vi" ? "các đoạn âm" : "the bursts", "start"));
      out.push(tx("num", SX(0), 12, t.lang === "vi" ? "phổ của chúng" : "their spectra", "start"));
      return out.join("");
    },
  };
})());

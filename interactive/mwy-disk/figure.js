/* A1, chapter 10, fig:mwy-disk. Star counts from inside a disk of stars, with and without dust, as the still program
   figs/A1/a1-10-disk.py and its model in figs/A1/_a1_10.py. The disk is exponential, of scale length 2.6 kpc
   (blandhawthorn2016), cut at 15 kpc, and drawn as a thin sheet in the plane: its density of stars per unit area is
   exp(-R / 2.6 kpc) for R up to 15 kpc. Every star has the absolute magnitude M = 0 and the stars are counted to the
   magnitude 15, so a star is counted out to the distance d where 5 log10(d / 10 pc) + a d = 15, with a the dust in
   magnitudes per kiloparsec (eq:mwy-modulus-extinction); d is found by halving the interval from 0.001 to 100 kpc
   200 times. Without dust d = 10 kpc; with a = 1 mag/kpc (carroll2007) d = 2.78 kpc. The observer sits r kpc from
   the centre. The count toward the longitude l (0 toward the centre) is the sum of density times s ds along the
   line of sight out to d, in 400 steps, for each whole degree from -180 to 180. The model gives d, the ratio q of the
   count toward the centre to the count away from it, and the two curves. At the start values (a = 1 mag/kpc,
   r = 8.2 kpc) q = 4.1; without dust q = 125. On the left the disk seen face-on, darker where it is denser, with the
   observer and the circles of the reach with dust (accent) and without (dashed); on the right the counts against l,
   on a log scale, in units of the count toward l = 90 degrees without dust. */
phbFigure("mwy-disk", (function () {
  var W = 640, H = 320;
  var CX = 150, CY = 150, K = 8.6;                       // the centre of the disk (px) and px per kpc
  var X0 = 372, X1 = 620, YT = 40, YB = 250;             // the graph (px)
  var LO = -1.5, HI = 1.5;                               // its log range
  var HD = 2.6, RE = 15.0, NS = 400;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r, style) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function pathd(c, pts) {
    var d = pts.map(function (p, i) { return (i ? "L" : "M") + f(p[0]) + " " + f(p[1]); }).join("");
    return '<path class="' + c + '" d="' + d + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }

  function reach(a) {
    var lo = 1e-3, hi = 100.0;
    for (var i = 0; i < 200; i++) {
      var mid = 0.5 * (lo + hi);
      if (5 * Math.log10(mid * 100.0) + a * mid > 15) hi = mid; else lo = mid;
    }
    return 0.5 * (lo + hi);
  }
  function density(x, y) {
    var r = Math.hypot(x, y);
    return r <= RE ? Math.exp(-r / HD) : 0;
  }
  // the counts toward l = -180, -179, ..., 180 degrees for the observer at r, out to the distance d
  function counts(r, d) {
    var out = [];
    for (var j = 0; j <= 360; j++) {
      var t = (j - 180) * Math.PI / 180, sum = 0;
      for (var i = 0; i < NS; i++) {
        var s = (i + 0.5) * d / NS;
        sum += density(r - s * Math.cos(t), s * Math.sin(t)) * s;
      }
      out.push(sum * d / NS);
    }
    return out;
  }
  function ratio(q, vi) { return mark(q >= 10 ? q.toFixed(0) : q.toFixed(1), vi); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = reach(v.a), d0 = reach(0);
      var dust = counts(v.r, d), clear = counts(v.r, d0);
      var q = dust[180] / dust[0], q0 = clear[180] / clear[0];
      return {
        d: d, q: q, q0: q0, dust: dust, clear: clear,
        d_en: mark(d.toFixed(1), false) + " kpc", d_vi: mark(d.toFixed(1), true) + " kpc",
        a_en: mark(v.a.toFixed(1), false) + " mag/kpc", a_vi: mark(v.a.toFixed(1), true) + " mag/kpc",
        q_en: ratio(q, false), q_vi: ratio(q, true), q0_en: ratio(q0, false), q0_vi: ratio(q0, true),
        say: v.a === 0 ? "clear" : "dust",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      // the disk, darker where it is denser
      for (k = 30; k >= 1; k--) {
        var rr = k * 0.5;
        out.push(circ("fill-ink", CX, CY, rr * K, "fill-opacity:" + f(0.05 + 0.5 * Math.exp(-rr / HD))));
      }
      out.push(circ("muted", CX, CY, RE * K));
      out.push(circ("dot", CX, CY, 2.5), tx("num", CX + 6, CY - 5, vi ? "tâm" : "centre", "start"));
      var sx = CX, sy = CY + v.r * K;
      out.push('<circle class="ref" cx="' + f(sx) + '" cy="' + f(sy) + '" r="' + f(reach(0) * K) + '"/>');
      out.push('<circle class="path" cx="' + f(sx) + '" cy="' + f(sy) + '" r="' + f(m.d * K) + '"/>');
      out.push(circ("dot-a", sx, sy, 3.5));
      out.push(tx("lab", sx, sy + m.d * K + 13, vi ? "người quan sát" : "observer"));
      out.push(tx("num", 14, H - 12, it("a") + " = " + (vi ? m.a_vi : m.a_en) + ", " + it("d") + " = " +
        (vi ? m.d_vi : m.d_en), "start"));

      // the counts against l, on a log scale, in units of the count toward l = 90 without dust
      var ref = m.clear[270];
      function X(l) { return X0 + (l + 180) / 360 * (X1 - X0); }
      function Y(n) {
        var y = Math.log10(Math.max(n / ref, 1e-12));
        return YB - (Math.max(LO, Math.min(HI, y)) - LO) / (HI - LO) * (YB - YT);
      }
      out.push(ln("axis", X0, YB, X1, YB), ln("axis", X0, YB, X0, YT - 8));
      [[-1, "0,1"], [0, "1"], [1, "10"]].forEach(function (q) {
        var y = YB - (q[0] - LO) / (HI - LO) * (YB - YT);
        out.push(ln("grid", X0, y, X1, y), ln("tick", X0 - 4, y, X0, y),
          tx("num", X0 - 7, y + 3, vi ? q[1] : q[1].replace(",", "."), "end"));
      });
      [-180, -90, 0, 90, 180].forEach(function (l) {
        out.push(ln("tick", X(l), YB, X(l), YB + 4), tx("num", X(l), YB + 16, String(l).replace("-", "−") + "°"));
      });
      out.push(tx("num", (X0 + X1) / 2, YB + 34, (vi ? "kinh độ thiên hà " : "galactic longitude ") + it("l")));
      out.push(tx("num", X0, YT - 14, it("N") + "/" + it("N") + '<tspan class="sub" dy="2">90</tspan>', "start"));
      var pc = [], pd = [];
      for (k = 0; k <= 360; k++) {
        pc.push([X(k - 180), Y(m.clear[k])]);
        pd.push([X(k - 180), Y(m.dust[k])]);
      }
      out.push(pathd("line", pc), pathd("path", pd));
      out.push(tx("lab", X(0) + 8, Y(m.clear[180]) - 4, vi ? "không bụi" : "no dust", "start"));
      out.push(tx("lab a", X(120), Math.min(Y(m.dust[300]) - 8, YB - 8), vi ? "có bụi" : "with dust"));
      return out.join("");
    },
  };
})());

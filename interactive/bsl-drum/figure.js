/* F4, chapter 10, fig:bsl-drum-mode. The membrane mode (n, k) of a drum head, u = J_n(j r/a) cos(n phi) cos(2 pi
   t/T), with j = j_{n,k} the k-th zero of J_n, for n from 0 to 3 and k from 1 to 3, at the time t from 0 to one
   period T. J_n is Bessel's integral on 256 steps, as in figs/F4/_f4_10.py, and j_{n,k} is found by a scan in steps
   of 0.05 and bisection. (a) The head seen from the elevation 28 degrees and turned by 35 degrees, as in
   figs/F4/f4-10-drum-mode.py: 10 rings by 36 sectors, drawn back to front, the height 0.32 a at the crest of the
   swing, accent where the head is up and grey where it is down, stronger for a larger height; the rim is held flat.
   (b) The shape along phi = 0, J_n(j r/a) cos(2 pi t/T) (accent), from r = 0 to a, with the nodal circles inside the
   rim as dots on the axis. The readout gives f/f_{0,1} = j_{n,k}/j_{0,1}, the frequency on the head of
   ex:bsl-drum-frequencies, f = j c/(2 pi a) with c = sqrt(S/sigma), S = 2.0e3 N/m, sigma = 0.26 kg/m^2 and a = 0.15
   m, and the counts of nodal diameters, n, and nodal circles inside the rim, k - 1. At the start, n = 1, k = 2 and t
   = 0, it is the still picture: j_{1,2} = 7.0156, the circle at 0.546 a, f = 653 Hz. */
phbFigure("bsl-drum", (function () {
  var W = 400, H = 224, EL = 28 * Math.PI / 180, AZ = 35 * Math.PI / 180, HT = 0.32, SC = 96, CX = 120, CY = 120;
  var BX0 = 262, BX1 = 388, BT = 40, BB = 176, C = Math.sqrt(2000 / 0.26) / (2 * Math.PI * 0.15);

  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function minus(s) { return s.charAt(0) === "-" ? "−" + s.slice(1) : s; }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function get(v, k, a, b, d) { var x = Number(v[k]); return clamp(isNaN(x) ? d : x, a, b); }
  var ST = 256, SN = [], i;
  for (i = 0; i < ST; i++) { SN.push(Math.sin(2 * Math.PI * i / ST)); }
  function jn(n, x) {
    var s = 0, k;
    for (k = 0; k < ST; k++) { s += Math.cos(n * 2 * Math.PI * k / ST - x * SN[k]); }
    return s / ST;
  }
  var ZC = {};
  function zeros(n) {
    if (ZC[n]) { return ZC[n]; }
    var out = [], x = 0.5, y = jn(n, x), x1, y1, a, b, c, ya, yc, k;
    while (out.length < 3) {
      x1 = x + 0.05; y1 = jn(n, x1);
      if (y * y1 < 0) {
        a = x; b = x1; ya = y;
        for (k = 0; k < 60; k++) {
          c = 0.5 * (a + b); yc = jn(n, c);
          if ((yc < 0) === (ya < 0)) { a = c; ya = yc; } else { b = c; }
        }
        out.push(0.5 * (a + b));
      }
      x = x1; y = y1;
    }
    ZC[n] = out;
    return out;
  }
  function inputs(v) {
    return { n: Math.round(get(v, "n", 0, 3, 1)), k: Math.round(get(v, "k", 1, 3, 2)), t: get(v, "t", 0, 1, 0) };
  }
  // the view of figs/F4/f4-10-drum-mode.py: turned by AZ about the axis, seen from the elevation EL
  function proj(x, y, z) {
    var xr = x * Math.cos(AZ) + y * Math.sin(AZ), yr = -x * Math.sin(AZ) + y * Math.cos(AZ);
    return [CX + SC * xr, CY - SC * (yr * Math.sin(EL) + z * Math.cos(EL)), yr];
  }
  function PX(r) { return BX0 + (BX1 - BX0) * r; }
  function PY(y) { return BB - (BB - BT) * (y + 1.1) / 2.2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = inputs(v), j = zeros(p.n)[p.k - 1], j01 = zeros(0)[0];
      return { j: j, ratio: j / j01, f: j * C, diam: p.n, circ: p.k - 1,
        say: p.n === 0 && p.k === 1 ? "low" : "mode", n: p.n, k: p.k };
    },
    draw: function (v, m, tr) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = inputs(v), n = p.n, js = zeros(n), j = js[p.k - 1], ct = Math.cos(2 * Math.PI * p.t);
      var peak = 0, cells = [], a, b, q, r, ph, pts, d, u, op, rr = [], k;
      for (k = 0; k <= 400; k++) { peak = Math.max(peak, Math.abs(jn(n, j * k / 400))); }
      function height(r, ph) { return HT * jn(n, j * r) * Math.cos(n * ph) / peak; }
      // (a) the head: quads back to front, filled by the height at their middles
      for (a = 0; a < 10; a++) {
        for (b = 0; b < 36; b++) {
          q = [[a, b], [a + 1, b], [a + 1, b + 1], [a, b + 1]];
          pts = []; d = 0;
          q.forEach(function (c) {
            r = c[0] / 10; ph = 2 * Math.PI * c[1] / 36;
            var s = proj(r * Math.cos(ph), r * Math.sin(ph), height(r, ph) * ct);
            pts.push(f(s[0]) + "," + f(s[1])); d += s[2] / 4;
          });
          u = height((a + 0.5) / 10, 2 * Math.PI * (b + 0.5) / 36) * ct / HT;
          cells.push([d, u, pts.join(" ")]);
        }
      }
      cells.sort(function (x, y) { return y[0] - x[0]; });
      cells.forEach(function (c) {
        op = 0.12 + 0.55 * Math.min(1, Math.abs(c[1]));
        out.push('<polygon class="bg" points="' + c[2] + '"/>');
        out.push('<polygon class="' + (c[1] >= 0 ? "fill-a" : "fill-ink") + '" fill-opacity="' + f(op) +
          '" points="' + c[2] + '"/>', '<polygon class="muted" stroke-opacity="0.3" points="' + c[2] + '"/>');
      });
      pts = [];
      for (k = 0; k <= 180; k++) {
        ph = 2 * Math.PI * k / 180; q = proj(Math.cos(ph), Math.sin(ph), 0); pts.push(f(q[0]) + "," + f(q[1]));
      }
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", 12, 16, "(a)", "start"));
      // (b) the shape along phi = 0
      out.push(ln("axis", BX0, BB, BX1 + 6, BB), ln("axis", BX0, BB, BX0, BT - 6), ln("grid", BX0, PY(0), BX1, PY(0)));
      [0, 0.5, 1].forEach(function (t) {
        out.push(ln("tick", PX(t), BB, PX(t), BB - 4), tx("num", PX(t), BB + 13, String(t).replace(".", tr.lang === "vi" ? "," : ".")));
      });
      [-1, 0, 1].forEach(function (t) {
        out.push(ln("tick", BX0, PY(t), BX0 + 4, PY(t)), tx("num", BX0 - 4, PY(t) + 3.5, minus(String(t)), "end"));
      });
      for (k = 0; k <= 200; k++) { rr.push(f(PX(k / 200)) + "," + f(PY(jn(n, j * k / 200) * ct))); }
      out.push('<polyline class="path" points="' + rr.join(" ") + '"/>');
      for (k = 0; k < p.k - 1; k++) {
        out.push('<circle class="dot-a" cx="' + f(PX(js[k] / j)) + '" cy="' + f(PY(0)) + '" r="3"/>');
      }
      out.push(tx("num", BX1 + 6, BB + 27, it("r") + "/" + it("a"), "end"));
      out.push(tx("lab", BX0 - 30, 16, "(b)", "start"));
      out.push(tx("lab", W / 2, H - 6, "mode (" + n + ", " + p.k + ")"));
      return out.join("");
    },
  };
})());

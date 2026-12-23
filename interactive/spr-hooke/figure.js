/* S14, chapter 12, fig:spr-hooke-graph (sec:spr-hooke). The test spring of figs/S14/_s14_12a.py: natural length
   L0 = 0.100 m, k = 25 N/m, loads of 100 g (0.981 N each, with g = 9.81 m/s^2). The force on the spring is the weight
   of the loads. Up to the limit of proportionality F_P the extension is F/k (eq:spr-hooke); past it the model of the
   helper, x = F/k + BEND (F - F_P)^2 (extension()). E is the elastic limit F_E. Past E, the loads taken off leave the
   spring longer by x - F/k: it goes back along a line of slope k. The reader adds or takes off loads.
   Left, as the still figs/S14/s14-12-loads.py: the spring to scale (S px for each metre) beside a ruler in
   centimetres, with the loads on a hanger, a dashed line at the bottom of the spring with no load, and a dimension
   arrow for the extension x. Right, as the still figs/S14/s14-12-hooke-graph.py: the force against the extension, the
   curve of the model (in the accent colour up to the load of the reader, grey after it), a dot for each number of
   loads (filled when the reader has reached it), the points P and E, and, past E, the dashed line of the spring as
   the loads come off. A thin dashed line continues F = kx past P, so the bend shows. */
phbFigure("spr-hooke", (function () {
  var G = 9.81, K = 25, L0 = 0.100, MLOAD = 0.100, FP = 5.5, FE = 6.0, BEND = 0.03, NMAX = 7;
  var W = 520, H = 320;
  var S = 520, TOP = 30, RX = 26, SX = 100, CW = 12;               // the left drawing: px for each metre, top, ruler, spring
  var X0 = 232, X1 = 470, Y0 = 280, Y1 = 40, XM = 0.36, FM = 7.6;   // the graph: x from 0 to 0.36 m, F from 0 to 7.6 N
  var NAMES = {
    P: ["limit of proportionality", "giới hạn tỉ lệ"],
    E: ["elastic limit", "giới hạn đàn hồi"],
    off: ["loads taken off", "khi bỏ quả nặng ra"],
    none: ["no load", "không tải"]
  };
  function ext(F) { return F / K + (F > FP ? BEND * (F - FP) * (F - FP) : 0); }
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function pl(c, ps, extra) {
    return '<polyline class="' + c + '" points="' + ps.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"' + (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function dot(c, x, y, r, extra) {
    return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"' + (extra || "") + "/>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  var THIN = ' style="stroke-width:0.7"';
  function spring(out, x, y1, y2, coils) {   // as ph.spring: straight ends, then a zigzag of `coils` turns
    var L = y2 - y1, lead = Math.min(4.5, L / 5), body = L - 2 * lead, m = 2 * coils, ps = [[x, y1], [x, y1 + lead]], i;
    for (i = 0; i < m; i++) ps.push([x + (i % 2 === 0 ? 1 : -1) * CW / 2, y1 + lead + (i + 0.5) * body / m]);
    ps.push([x, y2 - lead], [x, y2]);
    out.push(pl("line", ps, ' style="stroke-width:1.1"'));
  }
  function hanger(out, x, y, n) {             // as hanger() of the helper: a hook, a stem and n slotted masses
    out.push('<path class="line" d="M' + f(x) + "," + f(y) + " a2.6,2.6 0 1 1 -2.6,2.6" + '" style="stroke-width:1"/>');
    out.push(ln("line", x, y + 5.2, x, y + 10, ' style="stroke-width:1"'));
    for (var i = 0; i < n; i++) out.push(rect("ground", x - 10, y + 10 + 5 * i, 20, 5, THIN));
    return y + 10 + 5 * n;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), F = n * MLOAD * G, x = ext(F), set = F > FE ? x - F / K : 0;
      var say = F <= FP ? "line" : F <= FE ? "bend" : "set";
      return { n: n, m: n * MLOAD, F: F, x: x, xcm: 100 * x, Fk: F / K, Fx: F / x, k: K, over: x - F / K,
        hooke: Math.abs(x - F / K) <= 1e-12, set: set, FP: FP, FE: FE, xP: ext(FP), xE: ext(FE), say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var k, Y = function (d) { return TOP + S * d; };
      // the ruler: 0 at the top, down to 45 cm, numbers every 10 cm
      out.push(rect("body", RX, TOP, 10, S * 0.45, ' style="stroke-width:0.8;fill:var(--grid0, #e4e4e4);fill-opacity:0.35"'));
      for (k = 0; k <= 45; k++) {
        var yy = Y(k / 100), big = k % 5 === 0;
        out.push(ln("tick", RX + 10, yy, RX + 10 - (big ? 6 : 3), yy, ' style="stroke-width:0.6"'));
        if (k % 10 === 0) out.push(tx("num", RX - 4, yy + 3.5, t.num(k, 0), "end"));
      }
      out.push(tx("num", RX + 5, Y(0.45) + 13, "cm"));
      // the ceiling, the spring, the loads
      out.push(ln("line", SX - 40, TOP, SX + 50, TOP, ' style="stroke-width:1.3"'));
      for (k = SX - 36; k <= SX + 50; k += 9) out.push(ln("muted", k, TOP, k - 6, TOP - 8, THIN));
      var bot = Y(L0 + m.x);
      spring(out, SX, TOP, bot, 8);
      var low = hanger(out, SX, bot, m.n);
      out.push(tx("num", SX, low + 13, t.num(100 * m.n, 0) + " g"));
      // the bottom with no load, and the extension
      out.push(ln("ref", RX + 12, Y(L0), SX + 46, Y(L0)));
      var dx = SX + 34, y1 = Y(L0), y2 = bot;
      out.push(ln("tick", dx - 3, y2, dx + 3, y2, THIN), ln("line", dx, y1, dx, y2, ' style="stroke-width:0.8"'));
      out.push('<polygon class="fill-ink" points="' + f(dx) + "," + f(y1) + " " + f(dx - 2.4) + "," + f(y1 + 5) + " " +
        f(dx + 2.4) + "," + f(y1 + 5) + '"/>');
      out.push('<polygon class="fill-ink" points="' + f(dx) + "," + f(y2) + " " + f(dx - 2.4) + "," + f(y2 - 5) + " " +
        f(dx + 2.4) + "," + f(y2 - 5) + '"/>');
      out.push(tx("lab a", dx + 6, (y1 + y2) / 2 + 4, it("x"), "start"));
      // the graph
      function PX(x) { return X0 + (X1 - X0) * x / XM; }
      function PY(F) { return Y0 - (Y0 - Y1) * F / FM; }
      for (k = 0; k <= 0.3 + 1e-9; k += 0.1) {
        out.push(ln("tick", PX(k), Y0, PX(k), Y0 + 4), tx("num", PX(k), Y0 + 15, t.num(k, k === 0 ? 0 : 1)));
      }
      for (k = 0; k <= 6; k += 2) out.push(ln("tick", X0 - 4, PY(k), X0, PY(k)), tx("num", X0 - 7, PY(k) + 3.5, t.num(k, 0), "end"));
      out.push(ln("axis", X0, Y0, X1 + 8, Y0), ln("axis", X0, Y0, X0, Y1 - 10));
      out.push(tx("lab", X1 + 12, Y0 + 4, it("x") + " (m)", "start"), tx("lab", X0 + 6, Y1 - 12, it("F") + " (N)", "start"));
      // F = kx carried on past P, thin and dashed
      out.push(ln("ref", PX(m.xP), PY(FP), PX(7.4 / K), PY(7.4)));
      out.push(tx("num", PX(7.4 / K) - 4, PY(7.4) - 3, it("F") + " = " + it("k") + it("x"), "end"));
      // the curve of the model: done in the accent colour, still to come in grey
      var Fn = NMAX * MLOAD * G, done = [], rest = [];
      for (k = 0; k <= 200; k++) {
        var F = Fn * k / 200, p = [PX(ext(F)), PY(F)];
        if (F <= m.F + 1e-9) done.push(p);
        if (F >= m.F - 1e-9) rest.push(p);
      }
      done.push([PX(m.x), PY(m.F)]);
      rest.unshift([PX(m.x), PY(m.F)]);
      if (rest.length > 1) out.push(pl("muted", rest, ' style="stroke-width:1.2"'));
      out.push(pl("path", done));
      // past E: the spring as the loads come off, a line of slope k down to the extension axis
      if (m.F > FE) {
        out.push(ln("ref", PX(m.x), PY(m.F), PX(m.set), PY(0), ' style="stroke-width:1.1"'));
        var lx = (PX(m.x) + PX(m.set)) / 2 + 6;
        out.push(tx("lab", lx, PY(m.F / 2) + 4, NAMES.off[vi], "start"));
      }
      // the points P and E
      [["P", m.xP, FP], ["E", m.xE, FE]].forEach(function (q) {
        out.push(dot("body", PX(q[1]), PY(q[2]), 4, ' style="stroke-width:0.9"'));
        out.push(tx("lab", PX(q[1]) - 5, PY(q[2]) - 7, it(q[0]), "end"));
      });
      // a dot for each number of loads: filled up to the load of the reader
      for (k = 1; k <= NMAX; k++) {
        var Fk = k * MLOAD * G;
        if (k === m.n) continue;
        out.push(k < m.n ? dot("dot", PX(ext(Fk)), PY(Fk), 2.6) : dot("body", PX(ext(Fk)), PY(Fk), 2.4, ' style="stroke-width:0.8"'));
      }
      if (m.n > 0) out.push(dot("dot-a", PX(m.x), PY(m.F), 4.2, ' style="stroke:var(--paper, #fff);stroke-width:1"'));
      // the legend of P and E, at the top left of the graph
      out.push(tx("lab", X0 + 14, Y1 + 4, it("P"), "start"), tx("lab", X0 + 30, Y1 + 4, NAMES.P[vi], "start"));
      out.push(tx("lab", X0 + 14, Y1 + 21, it("E"), "start"), tx("lab", X0 + 30, Y1 + 21, NAMES.E[vi], "start"));
      return out.join("");
    }
  };
})());

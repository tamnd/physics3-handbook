/* S14, chapter 6, fig:inr-net-force. A box of m = 60 kg (made up) slides to the right on a floor with no friction.
   Two hands push it along its line of motion: the back hand forward with F1, the front hand backward with F2. The net
   force along the floor is F_net = F1 - F2, forward positive, and the box has the acceleration a = F_net / m. It
   starts at V0 = 2.0 m/s and is drawn at equal times, once each second, at t = 0, 1, 2 and 3 s: x = V0 t + a t^2 / 2
   and v = V0 + a t, as net_x and net_v of figs/S14/_s14_06a.py with 1 m for a square and 1 s for a step. The pushes
   go up to 40 N, so the box never turns back before the last picture (at -40 N it just stops there).
   Top, the box with the two pushes drawn from its middle, as in the still figs/S14/s14-06-net-force.py and
   fig:inr-one-line (K px for each newton), and the net force under it in the accent. Bottom, the box at the four
   times on the floor, to scale (SX px for each metre), with the open arrow of its velocity over each picture (KV px
   for each m/s). At the start values, 30 N each way, it is panel (a) of the still; 40 N and 10 N give panel (b), and
   10 N and 40 N panel (c). */
phbFigure("inr-net-force", (function () {
  var M = 60, V0 = 2, T = 3, TOL = 1e-9;
  var W = 500, H = 196;
  var BX = 250, BY = 40, BW = 44, BH = 30, K = 2;          // the box with its forces, and px for each newton
  var NY = BY + 34;                                        // the net force, under the box
  var FY = 150, X0 = 40, SX = 44, S = 11, KV = 9;          // the floor, x = 0, px for each metre, the small box
  var NAMES = {
    back: ["push of the back hand", "lực đẩy của tay phía sau"],
    front: ["push of the front hand", "lực đẩy của tay phía trước"],
    net: ["net force", "hợp lực"]
  };

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function rect(c, x, y, w, h, extra) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  // a name of two lines, its middle at the height y
  function name(c, x, y, lines, anchor) {
    var s = "";
    lines.forEach(function (l, i) { s += '<tspan x="' + f(x) + '" y="' + f(y - 2.5 + 13 * i) + '">' + l + "</tspan>"; });
    return '<text class="' + c + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2, extra) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = Math.min(7, n), w = 3.6, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by, extra) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"' + (extra || "") + "/>";
  }
  // the open arrow of a velocity, along the line y from x0 to x1 (x1 > x0)
  function open(x0, x1, y) {
    var hl = Math.min(7, 0.6 * (x1 - x0)), b = x1 - hl, sw = 2.2, hw = 5;
    var p = [[x0, y - sw], [b, y - sw], [b, y - hw], [x1, y], [b, y + hw], [b, y + sw], [x0, y + sw]];
    return '<polygon class="soft" points="' + p.map(function (q) { return f(q[0]) + "," + f(q[1]); }).join(" ") + '"/>';
  }
  function Fs(s) { return '<tspan class="it">F</tspan><tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3"> </tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var F = v.Ff - v.Fb, a = F / M, xs = [], vs = [];
      for (var n = 0; n <= T; n++) { xs.push(V0 * n + 0.5 * a * n * n); vs.push(V0 + a * n); }
      var say = Math.abs(F) < TOL ? "same" : F > 0 ? "grows" : "shrinks";
      return { Fnet: F, Fsize: Math.abs(F), a: a, asize: Math.abs(a), v3: V0 + a * T, x3: xs[T], xs: xs, vs: vs,
        say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var i;
      // the box with the two pushes from its middle, drawn a little apart so that they do not cover each other
      out.push(rect("ground", BX - BW / 2, BY - BH / 2, BW, BH, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1.2"'));
      var LF = K * v.Ff, LB = K * v.Fb;
      if (LF > 0.5) out.push(arrow("vel", BX, BY - 5, BX + LF, BY - 5));
      if (LB > 0.5) out.push(arrow("vel", BX, BY + 5, BX - LB, BY + 5));
      out.push('<circle class="dot" cx="' + f(BX) + '" cy="' + f(BY) + '" r="2"/>');
      out.push(name("lab", Math.max(BX + LF, BX + BW / 2) + 8, BY - 5,
        [NAMES.back[vi], t.num(v.Ff, 0) + " N"], "start"));
      out.push(name("lab", Math.min(BX - LB, BX - BW / 2) - 8, BY + 5,
        [NAMES.front[vi], t.num(v.Fb, 0) + " N"], "end"));
      // the net force under the box, in the accent
      var LN = K * m.Fnet, sign = m.Fnet > TOL ? "+" : "";
      if (Math.abs(LN) > 0.5) out.push(arrow("force", BX, NY, BX + LN, NY));
      else out.push('<circle class="dot-a" cx="' + f(BX) + '" cy="' + f(NY) + '" r="3"/>');
      out.push(tx("lab a", BX, NY + 20, NAMES.net[vi] + " " + Fs("net") + "= " + sign + t.num(m.Fnet, 0) + " N"));
      // the box at equal times on the floor, with the open arrow of its velocity over each picture
      out.push(ln("line", 22, FY, 486, FY));
      for (i = 0; i <= 10; i++) out.push(ln("tick", X0 + SX * i, FY, X0 + SX * i, FY + 4));
      for (i = 0; i <= 8; i += 2) out.push(tx("num", X0 + SX * i, FY + 15, String(i)));
      out.push(tx("lab", X0 + SX * 10, FY + 16, '<tspan class="it">x</tspan> (m)'));
      m.xs.forEach(function (x, n) {
        var cx = X0 + SX * x, L = KV * m.vs[n];
        out.push(rect("ground", cx - S / 2, FY - S, S, S, ' style="stroke:var(--ink, #1a1a1a);stroke-width:1"'));
        if (L > 1) out.push(open(cx - 2, cx - 2 + L, FY - S - 9));
      });
      out.push(tx("num", 22, H - 6, vi ? "Một hình mỗi giây; mũi tên rỗng là vận tốc của cái hộp."
        : "One picture each second; the open arrow is the velocity of the box.", "start"));
      return out.join("");
    }
  };
})());

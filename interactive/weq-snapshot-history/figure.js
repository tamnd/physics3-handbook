/* M2, chapter 6, fig:weq-snapshot-history. The harmonic wave y = A cos(omega t - k x) of ex:weq-shake: A = 2.0 cm,
   v = 4.0 m/s, f from the slider, omega = 2 pi f, k = omega/v (@eq:weq-omega-vk). (a) The snapshot, y against x from
   0 to 4.5 m at the time t (accent), and the snapshot at t = 0 (grey) when t > 0. (b) The history, y against t from 0
   to 1.125 s at the place x (accent), and the history at x = 0 (grey) when x > 0. The dot is the same piece in both
   graphs. The double arrow lambda joins two crests (or two troughs) of the live snapshot, the double arrow T two
   crests (or troughs) of the live history, and A goes from the middle line down to a trough. The slider ranges keep
   one full wavelength and one full period in each window. The names of the curves sit at their right ends, 12 px
   apart at least. At f = 2.0 Hz, x = 0 and t = 0 the picture is the still one, figs/M2/m2-06-snapshot-history.py,
   where the windows hold 2.25 wavelengths and 2.25 periods. */
phbFigure("weq-snapshot-history", (function () {
  var A = 2, V = 4, XM = 4.5, TM = 1.125, TAU = 2 * Math.PI;
  var W = 340, H = 222, X0 = 18, PW = 268, AS = 26, YA = 66, YB = 172;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function head(x1, y1, x2, y2) {
    var d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d;
    return '<polygon class="vel head" points="' + f(x2) + "," + f(y2) + " " + f(x2 - 6 * ux - 3.2 * uy) + "," +
      f(y2 - 6 * uy + 3.2 * ux) + " " + f(x2 - 6 * ux + 3.2 * uy) + "," + f(y2 - 6 * uy - 3.2 * ux) + '"/>';
  }
  function arrow(x1, y1, x2, y2) { return ln("vel", x1, y1, x2, y2) + head(x1, y1, x2, y2); }
  function both(x1, y1, x2, y2) { return ln("vel", x1, y1, x2, y2) + head(x1, y1, x2, y2) + head(x2, y2, x1, y1); }
  function curve(c, g, n) {
    var p = [], i;
    for (i = 0; i <= 400; i++) p.push(f(X0 + PW * i / 400) + "," + f(g(n * i / 400)));
    return '<polyline class="' + c + '" points="' + p.join(" ") + '"/>';
  }
  // names at the right ends of the curves, in the order of their heights, at least 12 px apart
  function names(out, list, lo, hi) {
    list.sort(function (p, q) { return p.y - q.y; });
    var i;
    for (i = 0; i < list.length; i++) list[i].p = Math.max(list[i].y, i ? list[i - 1].p + 12 : lo);
    for (i = list.length - 1; i >= 0; i--) list[i].p = Math.min(list[i].p, i < list.length - 1 ? list[i + 1].p - 12 : hi);
    list.forEach(function (e) { out.push(tx(e.c, X0 + PW + 5, e.p, e.s, "start")); });
  }
  // the first pair of crests (or troughs) one repeat apart inside [0, top]; phase s(u) = c0 + u*rate
  function pair(c0, rep, top) {
    var s = ((c0 % rep) + rep) % rep;        // the first crest
    if (s + rep <= top) return s;
    s = (s + rep / 2) % rep;                 // the first trough
    return s + rep <= top ? s : null;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = TAU * v.f, k = w / V, ph = w * v.t - k * v.x, sn = Math.sin(ph), cs = Math.cos(ph);
      if (Math.abs(sn) < 1e-9) sn = 0;
      if (Math.abs(cs) < 1e-9) cs = 0;
      var u = -A / 100 * w * sn;
      return { lam: V / v.f, T: 1 / v.f, y: A * cs, u: u, speed: Math.abs(u),
        say: sn === 0 ? (cs > 0 ? "crest" : "trough") : u > 0 ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var w = TAU * v.f, k = w / V, vi = t.lang === "vi";
      function snap(tt) { return function (x) { return YA - AS * Math.cos(w * tt - k * x); }; }
      function hist(xx) { return function (s) { return YB - AS * Math.cos(w * s - k * xx); }; }
      var XA = function (x) { return X0 + PW * x / XM; }, XB = function (s) { return X0 + PW * s / TM; };
      [[YA, "x"], [YB, "t"]].forEach(function (r) {
        out.push(ln("axis", X0, r[0], X0 + PW + 3, r[0]), ln("axis", X0, r[0] + 1.35 * AS, X0, r[0] - 1.65 * AS));
        out.push(tx("lab", X0 - 4, r[0] - 1.65 * AS + 9, it("y"), "end"));
      });
      // (a) the snapshot
      out.push(tx("lab", X0, 12, (vi ? "(a) ảnh chụp lúc " : "(a) snapshot at ") + it("t"), "start"));
      if (v.t > 0) out.push(curve("muted", snap(0), XM));
      out.push(curve("path", snap(v.t), XM));
      var la = [{ y: YA + 4, c: "lab", s: it("x") }, { y: snap(v.t)(XM) + 4, c: "lab a", s: vi ? "lúc " + it("t") : "at " + it("t") }];
      if (v.t > 0) la.push({ y: snap(0)(XM) + 4, c: "lab", s: it("t") + " = 0" });
      names(out, la, YA - 1.65 * AS + 4, YA + 1.35 * AS + 8);
      var c = pair(V * v.t, m.lam, XM), yl = YA - 1.32 * AS;
      if (c !== null) {
        out.push(both(XA(c), yl, XA(c + m.lam), yl), tx("lab", XA(c + m.lam / 2), yl - 4, it("λ")));
      }
      // A from the middle line down to the first trough
      var tr = ((V * v.t + m.lam / 2) % m.lam), xa = XA(tr);
      out.push(both(xa, YA, xa, YA + AS), tx("lab", xa + 4, YA + AS / 2 + 4, it("A"), "start"));
      out.push(arrow(XA(3.3), 10, XA(4.1), 10), tx("lab", XA(3.3) - 4, 14, it("v"), "end"));
      out.push('<circle class="dot-a" cx="' + f(XA(v.x)) + '" cy="' + f(YA - AS * m.y / A) + '" r="3"/>');
      // (b) the history
      out.push(tx("lab", X0, YB - 54, (vi ? "(b) lịch sử tại " : "(b) history at ") + it("x"), "start"));
      if (v.x > 0) out.push(curve("muted", hist(0), TM));
      out.push(curve("path", hist(v.x), TM));
      var lb = [{ y: YB + 4, c: "lab", s: it("t") }, { y: hist(v.x)(TM) + 4, c: "lab a", s: vi ? "tại " + it("x") : "at " + it("x") }];
      if (v.x > 0) lb.push({ y: hist(0)(TM) + 4, c: "lab", s: it("x") + " = 0" });
      names(out, lb, YB - 1.65 * AS + 4, YB + 1.35 * AS + 8);
      var d = pair(k * v.x / w, m.T, TM);
      if (d !== null) {
        out.push(both(XB(d), YB - 1.32 * AS, XB(d + m.T), YB - 1.32 * AS), tx("lab", XB(d + m.T / 2), YB - 1.32 * AS - 4, it("T")));
      }
      out.push('<circle class="dot-a" cx="' + f(XB(v.t)) + '" cy="' + f(YB - AS * m.y / A) + '" r="3"/>');
      return out.join("");
    },
  };
})());

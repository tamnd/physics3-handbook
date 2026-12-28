/* Chapter 7, fig:ham-maps. A square of states of the oscillator H = (p^2 + q^2)/2, side 0.4 about q = 1, p = 0,
   carried by n steps of the length h (sec:ham-leapfrog). The slider m picks the method: 0 Euler's method, 1 symplectic
   Euler, 2 the leapfrog, as Euler, SymplecticEuler and Leapfrog of examples/F5/verlet. Each method is linear on the
   oscillator, so the four corners carry the square. The dashed circle is the exact path of its centre; the dots are
   the centre after each step; the black outline is the start. It runs in the browser, so the last bits can differ from
   the Go output. */
phbFigure("ham-phase-area", (function () {
  var W = 400, H = 300, S = 46, X0 = 136, Y0 = 158, SIDE = 0.4;
  var NAME = { en: ["Euler\u2019s method", "symplectic Euler", "the leapfrog"],
    vi: ["phương pháp Euler", "Euler symplectic", "phương pháp nhảy cóc"] };
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200a</tspan>'; }
  function step(m, s, h) {
    var q = s[0], p = s[1];
    if (m === 0) return [q + h * p, p - h * q];
    if (m === 1) { p -= h * q; return [q + h * p, p]; }
    p -= h / 2 * q; q += h * p; p -= h / 2 * q;
    return [q, p];
  }
  function area(c) {
    var a = 0, i, j;
    for (i = 0; i < c.length; i++) {
      j = (i + 1) % c.length;
      a += c[i][0] * c[j][1] - c[j][0] * c[i][1];
    }
    return a / 2;
  }
  function px(s) { return f(X0 + S * Math.max(-40, Math.min(40, s[0]))) + "," +
    f(Y0 - S * Math.max(-40, Math.min(40, s[1]))); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = Math.round(Math.max(0, Math.min(2, Number(v.m)))), h = Math.max(0.1, Math.min(1, Number(v.h)));
      var n = Math.round(Math.max(0, Math.min(30, Number(v.n)))), d = SIDE / 2, k, i;
      var sq = [[1 - d, -d], [1 + d, -d], [1 + d, d], [1 - d, d]], c = [1, 0], path = [c];
      for (k = 0; k < n; k++) {
        for (i = 0; i < 4; i++) sq[i] = step(m, sq[i], h);
        c = step(m, c, h); path.push(c);
      }
      // the area and the energy are rounded to three decimals, as the readout shows them
      return { m: m, h: h, n: n, sq: sq, path: path, area: Math.round(1000 * area(sq)) / 1000,
        energy: Math.round(1000 * (c[0] * c[0] + c[1] * c[1])) / 1000,
        say: ["coarse", "mid", "fine"][m] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], ring = [], j, d = SIDE / 2, start, x = 262;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 18, vi ? "Một hình vuông trạng thái của dao động tử, mang đi bởi " + NAME.vi[m.m]
        : "A square of states of the oscillator, carried by " + NAME.en[m.m], "start"));
      out.push('<line class="tick" x1="' + f(X0 - S * 2.6) + '" y1="' + f(Y0) + '" x2="' + f(X0 + S * 2.6) +
        '" y2="' + f(Y0) + '"/>');
      out.push('<line class="tick" x1="' + f(X0) + '" y1="' + f(Y0 + S * 2.6) + '" x2="' + f(X0) + '" y2="' +
        f(Y0 - S * 2.6) + '"/>');
      out.push(tx("lab", X0 + S * 2.6, Y0 + 16, it("q"), "end"));
      out.push(tx("lab", X0 + 8, Y0 - S * 2.6 + 10, it("p"), "start"));
      for (j = -2; j <= 2; j++) {
        if (j === 0) continue;
        out.push('<line class="tick" x1="' + f(X0 + S * j) + '" y1="' + f(Y0 - 3) + '" x2="' + f(X0 + S * j) +
          '" y2="' + f(Y0 + 3) + '"/>');
        out.push(tx("num", X0 + S * j, Y0 + 15, (j < 0 ? "\u2212" : "") + t.num(Math.abs(j), 0)));
      }
      for (j = 0; j <= 96; j++) ring.push(px([Math.cos(j * Math.PI / 48), Math.sin(j * Math.PI / 48)]));
      out.push('<polyline class="ref" points="' + ring.join(" ") + '"/>');
      start = [[1 - d, -d], [1 + d, -d], [1 + d, d], [1 - d, d]].map(px);
      out.push('<polygon class="line" points="' + start.join(" ") + '"/>');
      out.push('<polygon class="soft" points="' + m.sq.map(px).join(" ") + '"/>');
      for (j = 1; j < m.path.length; j++) {
        out.push('<circle class="dot-a" cx="' + px(m.path[j]).split(",")[0] + '" cy="' + px(m.path[j]).split(",")[1] +
          '" r="1.6"/>');
      }
      out.push(tx("num", x, 60, it("h") + " = " + t.num(m.h, 1), "start"));
      out.push(tx("num", x, 78, it("n") + " = " + t.num(m.n, 0) + (vi ? " bước" : " steps"), "start"));
      out.push(tx("num", x, 96, (vi ? "thời gian " : "time ") + it("nh") + " = " + t.num(m.n * m.h, 1), "start"));
      out.push(tx("num", x, 124, (vi ? "Diện tích: " : "Area: ") + t.num(m.area, 3), "start"));
      out.push(tx("num", x, 142, (vi ? "lúc đầu " : "at the start ") + t.num(SIDE * SIDE, 2), "start"));
      out.push(tx("num", x, 170, (vi ? "Tâm: " : "Centre: ") + it("E") + "/" + it("E") + sub("0") + " = " +
        t.num(m.energy, 3), "start"));
      out.push(tx("num", x, 230, vi ? "Nét đứt: đường đi đúng" : "Dashed: the true path", "start"));
      out.push(tx("num", x, 248, vi ? "Chấm: tâm sau mỗi bước" : "Dots: the centre", "start"));
      out.push(tx("num", x, 266, vi ? "Viền đen: hình lúc đầu" : "Black outline: the start", "start"));
      return out.join("");
    },
  };
})());

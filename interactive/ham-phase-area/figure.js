/* Chapter 7, fig:ham-maps. A square of states of the oscillator H = (p^2 + q^2)/2, side 0.4 about q = 1, p = 0,
   carried by n steps of the length h (sec:ham-leapfrog). The slider m picks the method: 0 Euler's method, 1 symplectic
   Euler, 2 the leapfrog, as Euler, SymplecticEuler and Leapfrog of examples/F5/verlet. Each method is linear on the
   oscillator, so the four corners carry the square. The dashed circle is the exact path of its centre; the dots are
   the centre after each step; the black outline is the start. The drawing is clipped to the plot, |q| <= 3.3 and
   |p| <= 3.5, left of the column of text; when the square leaves the plot, the text says so. It runs in the browser,
   so the last bits can differ from the Go output. */
phbFigure("ham-phase-area", (function () {
  var W = 400, H = 300, S = 37, X0 = 132, Y0 = 162, SIDE = 0.4, QX = 3.3, PY = 3.5;
  var NAME = { en: ["Euler\u2019s method", "symplectic Euler", "the leapfrog"],
    vi: ["phương pháp Euler", "phương pháp Euler symplectic", "phương pháp nhảy cóc"] };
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
  function px(s) { return f(X0 + S * s[0]) + "," + f(Y0 - S * s[1]); }
  function inside(s) { return Math.abs(s[0]) <= QX && Math.abs(s[1]) <= PY; }
  // clip a polygon to the plot, one edge of the box at a time (Sutherland and Hodgman)
  function clip(poly) {
    var edges = [[0, 1, QX], [0, -1, QX], [1, 1, PY], [1, -1, PY]], e, k, a, b, ina, inb, out, r;
    for (e = 0; e < 4 && poly.length; e++) {
      var ax = edges[e][0], sg = edges[e][1], lim = edges[e][2];
      out = [];
      for (k = 0; k < poly.length; k++) {
        a = poly[k]; b = poly[(k + 1) % poly.length];
        ina = sg * a[ax] <= lim; inb = sg * b[ax] <= lim;
        if (ina) out.push(a);
        if (ina !== inb) {
          r = (lim - sg * a[ax]) / (sg * b[ax] - sg * a[ax]);
          out.push([a[0] + r * (b[0] - a[0]), a[1] + r * (b[1] - a[1])]);
        }
      }
      poly = out;
    }
    return poly;
  }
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
      var vi = t.lang === "vi", out = [], ring = [], j, d = SIDE / 2, start, x = 266, cut = clip(m.sq), seen;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tx("lab", 8, 18, vi ? "Một hình vuông trạng thái, theo " + NAME.vi[m.m]
        : "A square of states, carried by " + NAME.en[m.m], "start"));
      out.push('<line class="tick" x1="' + f(X0 - S * QX) + '" y1="' + f(Y0) + '" x2="' + f(X0 + S * QX) +
        '" y2="' + f(Y0) + '"/>');
      out.push('<line class="tick" x1="' + f(X0) + '" y1="' + f(Y0 + S * PY) + '" x2="' + f(X0) + '" y2="' +
        f(Y0 - S * PY) + '"/>');
      out.push(tx("lab", X0 + S * QX, Y0 - 7, it("q"), "end"));
      out.push(tx("lab", X0 + 8, Y0 - S * PY + 10, it("p"), "start"));
      for (j = -3; j <= 3; j++) {
        if (j === 0) continue;
        out.push('<line class="tick" x1="' + f(X0 + S * j) + '" y1="' + f(Y0 - 3) + '" x2="' + f(X0 + S * j) +
          '" y2="' + f(Y0 + 3) + '"/>');
        // the labels sit beside their ticks, clear of the dashed circle through q = -1 and q = 1
        out.push(tx("num", X0 + S * j + (j < 0 ? -3 : 3), Y0 + 15, (j < 0 ? "\u2212" : "") + t.num(Math.abs(j), 0),
          j < 0 ? "end" : "start"));
      }
      for (j = 0; j <= 96; j++) ring.push(px([Math.cos(j * Math.PI / 48), Math.sin(j * Math.PI / 48)]));
      out.push('<polyline class="ref" points="' + ring.join(" ") + '"/>');
      start = [[1 - d, -d], [1 + d, -d], [1 + d, d], [1 - d, d]].map(px);
      out.push('<polygon class="line" points="' + start.join(" ") + '"/>');
      if (cut.length > 2) out.push('<polygon class="soft" points="' + cut.map(px).join(" ") + '"/>');
      for (j = 1; j < m.path.length; j++) {
        if (!inside(m.path[j])) continue;
        out.push('<circle class="dot-a" cx="' + px(m.path[j]).split(",")[0] + '" cy="' + px(m.path[j]).split(",")[1] +
          '" r="1.6"/>');
      }
      seen = Math.abs(area(cut)) / Math.max(1e-300, Math.abs(area(m.sq)));
      // a large value as 1.7 x 10^8, so that the line stays inside the figure
      const big = v => {
        if (v < 1000) return t.num(v, 3);
        const e = Math.floor(Math.log10(v));
        return t.num(v / 10 ** e, 1) + " \u00d7 10<tspan dy=\"-5\" font-size=\"9\">" + e + "</tspan>";
      };
      out.push(tx("num", x, 60, it("h") + " = " + t.num(m.h, 1), "start"));
      out.push(tx("num", x, 78, it("n") + " = " + t.num(m.n, 0) + (vi ? " bước" : " steps"), "start"));
      out.push(tx("num", x, 96, (vi ? "thời gian " : "time ") + it("nh") + " = " + t.num(m.n * m.h, 1), "start"));
      out.push(tx("num", x, 124, (vi ? "Diện tích: " : "Area: ") + big(m.area), "start"));
      out.push(tx("num", x, 142, (vi ? "lúc đầu " : "at the start ") + t.num(SIDE * SIDE, 2), "start"));
      out.push(tx("num", x, 170, (vi ? "Tâm: " : "Centre: ") + it("E") + "/" + it("E") + sub("0") + " = " +
        big(m.energy), "start"));
      if (seen < 1e-9) {
        out.push(tx("num", x, 192, vi ? "Hình vuông đã ra" : "The square has left", "start"));
        out.push(tx("num", x, 206, vi ? "khỏi hình vẽ" : "the plot", "start"));
      } else if (seen < 0.999) {
        out.push(tx("num", x, 192, vi ? "Một phần hình vuông" : "Part of the square", "start"));
        out.push(tx("num", x, 206, vi ? "ở ngoài hình vẽ" : "is off the plot", "start"));
      }
      out.push(tx("num", x, 230, vi ? "Nét đứt: đường đi đúng" : "Dashed: the true path", "start"));
      out.push(tx("num", x, 248, vi ? "Chấm: tâm sau mỗi bước" : "Dots: the centre", "start"));
      out.push(tx("num", x, 266, vi ? "Viền đen: hình lúc đầu" : "Black outline: the start", "start"));
      return out.join("");
    },
  };
})());

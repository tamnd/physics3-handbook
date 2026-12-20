/* M1, chapter 3, fig:atwood-machine. Two masses on a string over an ideal pulley. The heavier one goes down with
   a = |m2 - m1| g / (m1 + m2), and the tension is F_T = 2 m1 m2 g / (m1 + m2), the function atwood() of
   figs/M1/_m1_03.py with g = 9.81 m/s^2. Left, the machine; the side of each block grows as the square root of its
   mass. Right, the forces against m2 for the m1 that the reader sets: the two weights, grey, and the tension, red,
   which always lies between them. With m1 = 1.0 kg the open circles are the three pairs of panel (c) of the still
   picture, figs/M1/m1-03-free-body-diagrams.py; at the start values, 1.0 and 1.2 kg, the live pair is its first. */
phbFigure("atwood-machine", (function () {
  var G = 9.81, PAIRS = [1.2, 2.0, 4.0];
  var W = 360, H = 214, CX = 74, PY = 46, PR = 22;
  var GX0 = 182, GK = 42, GY0 = 182, GF = 3.7;          // the graph: px per kg and px per N
  function GX(m) { return GX0 + GK * m; }
  function GY(F) { return GY0 - GF * F; }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1)), ux = (x2 - x1) / n, uy = (y2 - y1) / n;
    var h = 6, w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function sub(s, i) { return '<tspan class="it">' + s + '</tspan><tspan class="sub" dy="3">' + i + '</tspan>'; }
  function atwood(m1, m2) { return [(m2 - m1) * G / (m1 + m2), 2 * m1 * m2 * G / (m1 + m2)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = atwood(v.m1, v.m2), say = Math.abs(v.m2 - v.m1) < 1e-9 ? "balanced" : (v.m2 > v.m1 ? "m2down" : "m1down");
      return { m1: v.m1, m2: v.m2, a: Math.abs(r[0]), T: r[1], w1: v.m1 * G, w2: v.m2 * G, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s1, s2, y1, y2, al;
      // the machine
      out.push(ln("line", CX - 44, 16, CX + 44, 16));
      for (k = 0; k < 9; k++) out.push(ln("tick", CX - 42 + 10 * k, 16, CX - 36 + 10 * k, 10));
      out.push(ln("line", CX, 16, CX, PY));
      out.push(circ("ground", CX, PY, PR), circ("dot", CX, PY, 1.8));
      s1 = 22 * Math.sqrt(v.m1); s2 = 22 * Math.sqrt(v.m2);
      y1 = PY + 60; y2 = PY + 78;
      out.push(ln("line", CX - PR, PY, CX - PR, y1), ln("line", CX + PR, PY, CX + PR, y2));
      out.push('<rect class="soft" x="' + f(CX - PR - s1 / 2) + '" y="' + f(y1) + '" width="' + f(s1) + '" height="' +
        f(s1) + '"/>');
      out.push('<rect class="soft" x="' + f(CX + PR - s2 / 2) + '" y="' + f(y2) + '" width="' + f(s2) + '" height="' +
        f(s2) + '"/>');
      out.push(tx("lab", CX - PR, y1 + s1 + 12, sub("m", 1)), tx("num", CX - PR, y1 + s1 + 24, t.num(v.m1, 1) + " kg"));
      out.push(tx("lab", CX + PR, y2 + s2 + 12, sub("m", 2)), tx("num", CX + PR, y2 + s2 + 24, t.num(v.m2, 1) + " kg"));
      if (m.say !== "balanced") {
        al = 12 * m.a;                               // 12 px for each m/s^2
        var up = m.say === "m2down" ? 1 : -1;      // +1: m1 goes up
        out.push(arrow("force", CX - PR - 30, y1 + 18 + up * al / 2, CX - PR - 30, y1 + 18 - up * al / 2));
        out.push(arrow("force", CX + PR + 30, y2 + 18 - up * al / 2, CX + PR + 30, y2 + 18 + up * al / 2));
        out.push(tx("lab vel a", CX - PR - 36, y1 + 22, "a", "end"), tx("lab vel a", CX + PR + 36, y2 + 22, "a", "start"));
      }
      // the forces against m2
      for (k = 10; k <= 40; k += 10) {
        out.push(ln("grid", GX(0), GY(k), GX(4.2), GY(k)), tx("num", GX(0) - 4, GY(k) + 3.5, String(k), "end"));
      }
      for (k = 1; k <= 4; k++) out.push(tx("num", GX(k), GY0 + 13, String(k)));
      out.push(tx("num", GX(0) - 4, GY0 + 3.5, "0", "end"));
      out.push(ln("axis", GX(0), GY0, GX(4.2), GY0), ln("axis", GX(0), GY0, GX(0), GY(42)));
      out.push(tx("lab", GX(0) - 22, 12, t.lang === "vi" ? "lực (N)" : "force (N)", "start"));
      out.push(tx("lab", GX(4.2), GY0 + 26, sub("m", 2) + '<tspan dy="-3" dx="3">(kg)</tspan>', "end"));
      out.push(ln("alt", GX(0), GY(v.m1 * G), GX(4.2), GY(v.m1 * G)));
      out.push(ln("alt", GX(0), GY(0), GX(Math.min(4.2, 42 / G)), GY(Math.min(4.2 * G, 42))));
      var pts = [];
      for (k = 0; k <= 84; k++) pts.push(f(GX(k * 0.05)) + "," + f(GY(atwood(v.m1, k * 0.05)[1])));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      out.push(tx("lab", GX(0.08), GY(v.m1 * G) - 5, sub("m", 1) + '<tspan dy="-3" class="it">g</tspan>', "start"));
      out.push(tx("lab", GX(3.75) - 6, GY(3.75 * G), sub("m", 2) + '<tspan dy="-3" class="it">g</tspan>', "end"));
      out.push(tx("lab a", GX(4.2), GY(atwood(v.m1, 4.2)[1]) + (v.m1 > 2.5 ? 15 : -7),
        '<tspan class="it" font-weight="700">F</tspan><tspan class="sub" dy="3">T</tspan>', "end"));
      if (Math.abs(v.m1 - 1) < 1e-9) {
        PAIRS.forEach(function (q) {
          if (Math.abs(q - v.m2) < 1e-9) return;
          out.push(ln("muted", GX(q), GY(G), GX(q), GY(q * G)), circ("body", GX(q), GY(G), 2.4),
            circ("body", GX(q), GY(q * G), 2.4), circ("dot-a", GX(q), GY(atwood(1, q)[1]), 2.4));
        });
      }
      out.push(ln("line", GX(v.m2), GY(m.w1), GX(v.m2), GY(m.w2)));
      out.push(circ("body", GX(v.m2), GY(m.w1), 3.2), circ("body", GX(v.m2), GY(m.w2), 3.2),
        circ("dot-a", GX(v.m2), GY(m.T), 3.6));
      return out.join("");
    },
  };
})());

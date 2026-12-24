/* T1, chapter 11, fig:mxr-square. The four Maxwell relations on the square of fig:fre-square, with V and T above
   and S and p below (sec:mxr-relations). The slider picks the potential: 1 for U, 2 for H, 3 for F, 4 for G. The
   first slope (dX/dY)_Z runs along the solid path X, Y, Z; its partner (dW/dZ)_Y starts at the fourth corner W and
   runs along the dashed path W, Z, Y. The two paths share the edge Y-Z, on which the potential stands. The sign is
   plus when X and W share the top or the bottom edge and minus when they share a side, as in the still picture
   figs/T1/t1-11-square.py. */
phbFigure("mxr-square", (function () {
  var W = 320, H = 240, X0 = 110, Y0 = 50, L = 120, D = 7;
  var CORNER = { V: [0, 0], T: [1, 0], S: [0, 1], p: [1, 1] };
  var EDGE = { F: ["V", "T"], G: ["T", "p"], H: ["S", "p"], U: ["V", "S"] };
  var CASES = [["U", "TVS"], ["H", "TpS"], ["F", "SVT"], ["G", "SpT"]];
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function poly(c, pts) {
    return '<polygon class="' + c + '" points="' + pts.map(function (p) { return f(p[0]) + "," + f(p[1]); }).join(" ") +
      '"/>';
  }
  // a broad arrow of width w along y from (x, y0) to (x, y1), up or down, with a head of length h
  function vband(c, x, y0, y1, w) {
    var s = y1 > y0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(y1 - y0)), e = w / 2 + 4, yb = y1 - s * h;
    return poly(c, [[x - w / 2, y0], [x + w / 2, y0], [x + w / 2, yb], [x + e, yb], [x, y1], [x - e, yb],
      [x - w / 2, yb]]);
  }
  // a broad arrow of width w along x from (x0, y) to (x1, y), left or right
  function hband(c, x0, x1, y, w) {
    var s = x1 > x0 ? 1 : -1, h = Math.min(10, 0.4 * Math.abs(x1 - x0)), e = w / 2 + 4, xb = x1 - s * h;
    return poly(c, [[x0, y - w / 2], [xb, y - w / 2], [xb, y - e], [x1, y], [xb, y + e], [xb, y + w / 2],
      [x0, y + w / 2]]);
  }
  function at(n, inset) {
    var c = CORNER[n];
    return [X0 + L * c[0] + (c[0] < 0.5 ? inset : -inset), Y0 + L * c[1] + (c[1] < 0.5 ? inset : -inset)];
  }
  function fourth(path) {
    return ["V", "T", "S", "p"].filter(function (k) { return path.indexOf(k) < 0; })[0];
  }
  function sign(path) { return CORNER[path[0]][1] === CORNER[fourth(path)][1] ? 1 : -1; }
  // a path through the corners named, inset toward the middle, with a head at its end
  function run(c, hc, names, inset) {
    var pts = names.split("").map(function (n) { return at(n, inset); }), a = pts[pts.length - 2],
      b = pts[pts.length - 1], dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy), ux = dx / d, uy = dy / d;
    var tip = [b[0], b[1]], base = [b[0] - 9 * ux, b[1] - 9 * uy];
    return '<polyline class="' + c + '" points="' + pts.slice(0, -1).concat([base]).map(function (p) {
      return f(p[0]) + "," + f(p[1]);
    }).join(" ") + '"/>' + poly(hc, [tip, [base[0] - 4 * uy, base[1] + 4 * ux], [base[0] + 4 * uy, base[1] - 4 * ux]]);
  }
  function slope(a, b, c) {
    return "(∂" + it(a) + "/∂" + it(b) + ')<tspan class="sub" dy="3">' + it(c) + '</tspan><tspan dy="-3">\u200b</tspan>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var cs = CASES[v.k - 1];
      return { sign: sign(cs[1]), say: "rel" + v.k };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var cs = CASES[v.k - 1], pot = cs[0], path = cs[1], wn = fourth(path), e, a, b, n, c, mid, off;
      out.push(poly("muted", [at("V", 0), at("T", 0), at("p", 0), at("S", 0)]));
      a = at(EDGE[pot][0], 0);
      b = at(EDGE[pot][1], 0);
      out.push(poly("fill-ink", a[0] === b[0] ? [[a[0] - 2, a[1]], [a[0] + 2, a[1]], [b[0] + 2, b[1]], [b[0] - 2, b[1]]] :
        [[a[0], a[1] - 2], [a[0], a[1] + 2], [b[0], b[1] + 2], [b[0], b[1] - 2]]));
      for (n in CORNER) {
        c = at(n, 0);
        out.push(tx("lab", c[0] + (CORNER[n][0] < 0.5 ? -8 : 8), c[1] + (CORNER[n][1] < 0.5 ? -6 : 14), it(n)));
      }
      for (e in EDGE) {
        a = at(EDGE[e][0], 0);
        b = at(EDGE[e][1], 0);
        mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
        off = { F: [0, -8], G: [16, 4], H: [0, 18], U: [-16, 4] }[e];
        out.push(tx(e === pot ? "lab a" : "num", mid[0] + off[0], mid[1] + off[1], it(e)));
      }
      out.push(run("path", "fill-a", path, D));
      out.push(run("alt", "fill-ink", wn + path[2] + path[1], 2 * D));
      out.push(tx("lab", W / 2, 215, slope(path[0], path[1], path[2]) + " = " + (m.sign < 0 ? "−" : "") +
        slope(wn, path[2], path[1])));
      out.push(tx("lab", 12, 22, (vi ? "từ " : "from ") + it(pot), "start"));
      return out.join("");
    },
  };
})());

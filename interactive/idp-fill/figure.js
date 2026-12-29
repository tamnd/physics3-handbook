/* Q2, chapter 10, fig:idp-filling. Electrons fill the levels 1s to 5p in the order of n + l, one at a time. A function has
   g places: 2 for the spin 1/2, 1 for the spin 0 and 4 for the spin 3/2. A row of the table ends after a p level.
   ODD are the elements up to 54 that keep fewer electrons in s and more in d than the rule says. */
phbFigure("idp-fill", (function () {
  var W = 440, HT = 214, ROWS = [["1s"], ["2s", "2p"], ["3s", "3p"], ["4s", "3d", "4p"], ["5s", "4d", "5p"]];
  var L = { s: 1, p: 3, d: 5 }, ODD = [24, 29, 41, 42, 44, 45, 46, 47];
  var NAMES = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr " +
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe").split(" ");
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function box(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function edge(x, y, w, h) {
    return '<polygon class="axis" fill="none" points="' + [[x, y], [x + w, y], [x + w, y + h], [x, y + h]].map(function (p) {
      return f(p[0]) + "," + f(p[1]);
    }).join(" ") + '"/>';
  }
  function fill(v) {
    var g = [1, 2, 4][v.w - 1], left = Math.min(v.z, 27 * g), out = [], last = null;
    ROWS.forEach(function (levels, r) {
      var size = 0, here = 0;
      levels.forEach(function (name) {
        var room = g * L[name[1]], n = Math.min(room, left);
        left -= n; size += room; here += n;
        out.push({ name: name, row: r, room: room, n: n });
        if (n) last = { name: name, row: r, n: n };
      });
      if (last && last.row === r) { last.place = here; last.size = size; }
    });
    return { g: g, levels: out, last: last };
  }
  function word(v, q) {
    var a = q.last;
    if (v.z > 27 * q.g) return "end";
    if (v.w === 2 && ODD.indexOf(v.z) >= 0) return "odd";
    if (a.place === a.size) return "noble";
    if (a.row === 0) return "start";
    if (a.place === 1) return "first";
    if (a.place === a.size - 1) return "hole";
    return a.name[1];
  }
  return {
    view: "0 0 " + W + " " + HT,
    model: function (v) {
      var q = fill(v), a = q.last;
      return { r: a.row + 1, p: a.place, s: a.size, say: word(v, q) };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HT + '"/>'], vi = t.lang === "vi";
      var q = fill(v), g = q.g, cols = 9 * g, cw = Math.min(14, 252 / cols), X = 180, z = 0, end = Math.min(v.z, 27 * g);
      q.levels.forEach(function (a, i) {
        var y = 194 - 16.4 * i, k, x, red, mark, c, up;
        out.push(tx("num", 26, y + 4, a.name, "end"));
        for (k = 0; k < L[a.name[1]]; k++) out.push(edge(33 + 18 * k, y - 6.5, 16, 13));
        for (k = 0; k < a.n; k++) {
          c = k % L[a.name[1]]; mark = Math.floor(k / L[a.name[1]]);
          red = a.name === q.last.name && k === a.n - 1 ? "fill-a" : "fill-ink";
          x = 41 + 18 * c;
          if (g === 2) {
            up = mark ? 1 : -1; x += mark ? 3.4 : -3.4;
            out.push('<polygon class="' + red + '" points="' + f(x - 2.8) + "," + f(y - 4 * up) + " " + f(x + 2.8) + "," +
              f(y - 4 * up) + " " + f(x) + "," + f(y + 4 * up) + '"/>');
          } else {
            if (g === 4) { x += mark % 2 ? 3 : -3; up = mark > 1 ? 3 : -3; } else up = 0;
            out.push('<circle class="' + red + '" cx="' + f(x) + '" cy="' + f(y + up) + '" r="2.1"/>');
          }
        }
        if (a.n) out.push(tx("num", 128, y + 4, t.num(a.n, 0) + "/" + t.num(a.room, 0), "start"));
        for (k = 0; k < a.room; k++) {
          z++;
          c = a.name[1] === "p" ? cols - 3 * g + k : a.name[1] === "d" ? g + k : a.row || k < g - 1 ? k : cols - 1;
          if (z <= end) out.push(box(z === end ? "fill-a" : "fill-soft", X + cw * c, 36 + 24 * a.row, cw, 24));
          out.push(edge(X + cw * c, 36 + 24 * a.row, cw, 24));
        }
      });
      out.push(tx("lab", 78, 14, vi ? "các mức, từ dưới lên" : "the levels, from below"));
      out.push(tx("lab", X + cw * cols / 2, 24, vi ? "vị trí trong bảng" : "the place in the table"));
      out.push(tx("lab", X + cw * cols / 2, 184, NAMES[v.z - 1] + ", Z = " + t.num(v.z, 0)));
      return out.join("");
    },
  };
})());

/* F1, chapter 11, fig:phe-ladder. The energy for each kilogram of nine stores of energy, one row each, on one log
   axis from 10^2 to 10^17 J/kg, as figs/F1/f1-11-ladder.py (figs/F1/_f1_11.py, LADDER). The dashed lines are 1 eV
   for each 10 u (eq:phe-chem-rule) and 1 MeV for each 1 u. The reader moves a marker along the axis; the figure
   gives its value and rings the store within a factor of 3 of it, and the readout names that store. */
phbFigure("phe-energy-ladder", (function () {
  var W = 400, H = 262, XN = 140, X0 = 150, X1 = 384, LO = 2, HI = 17, YA = 228, Y0 = 210, DY = 20, YT = 26;
  var EV10U = 9648533.215665327, PETROL = 4.3e7;
  var RUNGS = [
    ["car", 385.8024691358025, "a car at 100 km/h", "ô tô ở 100 km/h"],
    ["lift", 9806.65, "lifted by 1 km", "nâng lên 1 km"],
    ["cell", 544695.6521739131, "an AA cell", "pin AA"],
    ["tnt", 4184000, "TNT", "TNT"],
    ["butter", 3.0e7, "butter", "bơ"],
    ["petrol", 4.3e7, "petrol", "xăng"],
    ["fission", 82099839354821.17, "fission of uranium 235", "phân hạch urani 235"],
    ["fusion", 639780212124488.6, "hydrogen to helium", "hydro thành heli"],
    ["mc2", 8.987551787368176e16, "all of the mass, mc²", "toàn bộ khối lượng, mc²"]];
  function f(x) { return Number(x).toFixed(2); }
  function X(lg) { return X0 + (X1 - X0) * (lg - LO) / (HI - LO); }
  function ln(c, x1, y1, x2, y2, style) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (style ? ' style="' + style + '"' : "") + "/>";
  }
  function tx(c, x, y, s, anchor, style) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '"' +
      (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
  }
  function sup(s) { return '<tspan class="sup" dy="-4">' + s + '</tspan><tspan dy="4">\u200b</tspan>'; }
  function nearest(lg) {                                      // the index of the nearest store and its distance in decades
    var best = 0, d = 99;
    RUNGS.forEach(function (r, i) {
      var e = Math.abs(Math.log10(r[1]) - lg);
      if (e < d) { d = e; best = i; }
    });
    return [best, d];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = nearest(v.lg), near = n[1] <= Math.log10(3);
      return { lg: v.lg, above: v.lg - Math.log10(PETROL), ev: Math.pow(10, v.lg) / EV10U,
        say: near ? RUNGS[n[0]][0] : v.lg > 8.2 && v.lg < 13.4 ? "gap" : "none" };
    },
    draw: function (v, m, t) {
      var en = t.lang !== "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var top = Y0 - DY * (RUNGS.length - 1) - 12, k, n = nearest(v.lg);
      for (k = LO; k <= HI; k++) {
        out.push(ln("tick", X(k), YA, X(k), YA + 4));
        if ((k - LO) % 3 === 0) {
          out.push(ln("grid", X(k), YA, X(k), top));
          out.push(tx("num", X(k), YA + 16, "10" + sup(String(k))));
        }
      }
      out.push(ln("axis", X0, YA, X1 + 8, YA));
      out.push(tx("lab", W - 2, YA + 30, "J/kg", "end"));
      [[Math.log10(EV10U), en ? "1 eV per 10 u" : "1 eV cho mỗi 10 u"],
       [Math.log10(EV10U) + 7, en ? "1 MeV per 1 u" : "1 MeV cho mỗi 1 u"]].forEach(function (d) {
        out.push(ln("ref", X(d[0]), YA, X(d[0]), top));
        out.push(tx("lab", X(d[0]), top - 4, d[1]));
      });
      RUNGS.forEach(function (r, i) {
        var y = Y0 - DY * i, x = X(Math.log10(r[1]));
        out.push(ln("grid", X0, y, X1, y));
        out.push(tx("lab", XN, y + 4, en ? r[2] : r[3], "end"));
        out.push('<circle class="' + (r[0] === "mc2" ? "dot-a" : "dot") + '" cx="' + f(x) + '" cy="' + f(y) + '" r="3.2"/>');
      });
      if (n[1] <= Math.log10(3)) {
        out.push('<circle class="path" cx="' + f(X(Math.log10(RUNGS[n[0]][1]))) + '" cy="' + f(Y0 - DY * n[0]) +
          '" r="7" style="stroke-width:1.5"/>');
      }
      // the marker and its value
      var xm = X(v.lg), p = Math.floor(v.lg + 1e-9), a = Math.pow(10, v.lg - p);
      var num = (en ? a.toFixed(1) : a.toFixed(1).replace(".", ",")) + " × 10" + sup(String(p)) + " J/kg";
      out.push(ln("path", xm, YA, xm, top + 4, "stroke-width:1.5"));
      out.push('<polygon class="fill-a" points="' + f(xm) + "," + f(YA) + " " + f(xm - 5) + "," + f(YA + 8) + " " +
        f(xm + 5) + "," + f(YA + 8) + '"/>');
      var right = xm + 8 + 80 < W;
      out.push(tx("lab a", xm + (right ? 6 : -6), YT - 10, num, right ? "start" : "end"));
      return out.join("");
    },
  };
})());

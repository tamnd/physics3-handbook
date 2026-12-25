/* M3, chapter 1, fig:cns-two-paths. A coin of radius 11.6 mm rolls without slipping from A to B, 0.30 m apart, seen
   from above. The reader sets the radius r of a loop on the way and the number N of times that the coin runs round
   it. The path is L = 0.30 m + 2 pi r N long, so the coin turns L/(2 pi 0.0116 m) times: 4.12 for the straight path
   and 8.43 for one loop of 5.0 cm, as in figs/M3/m3-01-two-paths.py. The coin ends at B with the same heading for
   every r and N, since each loop turns it through 360 degrees. Left, the path seen from above (800 px for one metre),
   with the coin as a short bar at A and at B; right, the coin seen from the side at B, with the mark on its rim, after
   the straight path and after this path. The mark starts at the top at A and turns clockwise as the coin rolls to the
   right. */
phbFigure("cns-coin", (function () {
  var RC = 0.0116, AB = 0.30, S = 800;
  var W = 360, H = 200, XA = 22, YL = 176, XB = XA + AB * S, X0 = XA + 0.45 * AB * S;
  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function arrow(c, x1, y1, x2, y2) {
    var n = Math.sqrt((x2 - x1) * (x2 - x1) + (y2 - y1) * (y2 - y1));
    if (n < 0.5) return "";
    var ux = (x2 - x1) / n, uy = (y2 - y1) / n, h = Math.min(6, n), w = 3.2, bx = x2 - ux * h, by = y2 - uy * h;
    return ln(c, x1, y1, bx, by) + '<polygon class="' + c + ' head" points="' + f(x2) + "," + f(y2) + " " +
      f(bx - uy * w) + "," + f(by + ux * w) + " " + f(bx + uy * w) + "," + f(by - ux * w) + '"/>';
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + r + '"/>'; }
  function turns(r, n) { return (AB + 2 * Math.PI * r * n) / (2 * Math.PI * RC); }
  function frac(x) { return x - Math.floor(x); }
  function wheel(out, x, y, deg, words, cls) {        // the coin from the side, the mark deg clockwise from the top
    var a = deg * Math.PI / 180, R = 19;
    out.push(circ("line", x, y, R));
    out.push(ln(cls === "dot-a" ? "force" : "muted", x, y, x + R * Math.sin(a), y - R * Math.cos(a)));
    out.push(circ(cls, x + R * Math.sin(a), y - R * Math.cos(a), 3.4));
    out.push(ln("tick", x, y - R - 3, x, y - R + 3));
    out.push(tx("num", x, y + R + 13, words));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = v.r / 100, n = Math.round(v.n), k = turns(r, n), k1 = turns(0, 0);
      return {
        L: AB + 2 * Math.PI * r * n, turns: k, mark: 360 * frac(k), mark1: Math.round(360 * frac(k1)),
        say: n === 0 || r === 0 ? "straight" : "loop",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var r = v.r / 100 * S, n = Math.round(v.n);
      // the path seen from above: the line from A to B and the loop, run n times
      out.push(ln("path", XA, YL, XB, YL));
      if (n > 0 && r > 0) {
        out.push(circ("path", X0, YL - r, r));
        out.push(arrow("path", X0 + r, YL - r + 4, X0 + r, YL - r - 2));
        if (n > 1) out.push(tx("lab", X0, YL - 2 * r - 6, "× " + n));
        if (r >= 16) {
          var q = r * Math.SQRT1_2;
          out.push(ln("muted", X0, YL - r, X0 - q, YL - r - q));
          out.push(tx("lab", X0 - q / 2 - 3, YL - r - q / 2 - 2, '<tspan class="it">r</tspan>', "end"));
        }
      }
      out.push(arrow("path", XA + 0.8 * AB * S - 8, YL, XA + 0.8 * AB * S + 8, YL));
      [XA, XB].forEach(function (x) {
        out.push('<rect class="fill-ink" x="' + f(x - RC * S) + '" y="' + f(YL - 2) + '" width="' +
          f(2 * RC * S) + '" height="4"/>');
      });
      out.push(tx("lab", XA, YL + 16, "A"), tx("lab", XB, YL + 16, "B"));
      out.push(tx("num", (XA + XB) / 2, YL + 16, "0" + (vi ? "," : ".") + "30 m"));
      // the coin from the side at B: after the straight path, and after this path
      var XW = 318;
      out.push(tx("num", XW, 18, vi ? "vạch ở B" : "mark at B"));
      wheel(out, XW, 58, 360 * frac(turns(0, 0)), vi ? "đường thẳng" : "straight", "dot");
      wheel(out, XW, 134, m.mark, vi ? "đường này" : "this path", "dot-a");
      return out.join("");
    },
  };
})());

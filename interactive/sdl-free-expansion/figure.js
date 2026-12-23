/* T1, chapter 7, fig:sdl-free-expansion. N molecules in a box whose wall has been pulled out. At the time 0 they
   are all in the left half. At each later time every molecule is somewhere at random in the whole box, with the
   chance 1/2 of being in the left half; the places come from a fixed seed, so the same N and time always give the
   same picture. All N are in the left half once in 2^N looks (sec:sdl-irreversible). */
phbFigure("sdl-free-expansion", (function () {
  var W = 380, H = 232, X0 = 30, Y0 = 40, BW = 320, BH = 160;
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
  // a small generator of random numbers from a seed (mulberry32)
  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) >>> 0;
      var r = Math.imul(a ^ (a >>> 15), 1 | a);
      r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
      return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
    };
  }
  function places(n, time) {
    var g = rng(1000 * time + n), out = [], i;
    for (i = 0; i < n; i++) out.push([time === 0 ? 0.5 * g() : g(), g()]);
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = places(v.n, v.time), left = 0, i;
      for (i = 0; i < p.length; i++) if (p[i][0] < 0.5) left++;
      var looks = Math.pow(2, v.n), say;
      if (v.time === 0) say = "start";
      else if (left === v.n) say = "all";
      else say = "some";
      return { left: left, looks: looks, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var p = places(v.n, v.time), i;
      out.push('<rect class="fill-grid" x="' + X0 + '" y="' + Y0 + '" width="' + BW + '" height="' + BH + '"/>');
      out.push('<rect class="line" x="' + X0 + '" y="' + Y0 + '" width="' + BW + '" height="' + BH + '"/>');
      out.push('<line class="ref" x1="' + (X0 + BW / 2) + '" y1="' + Y0 + '" x2="' + (X0 + BW / 2) + '" y2="' +
        (Y0 + BH) + '"/>');
      for (i = 0; i < p.length; i++) {
        out.push('<circle class="' + (p[i][0] < 0.5 ? "dot-a" : "dot") + '" cx="' + f(X0 + 8 + (BW - 16) * p[i][0]) +
          '" cy="' + f(Y0 + 8 + (BH - 16) * p[i][1]) + '" r="3.5"/>');
      }
      out.push(tx("lab", X0 + BW / 4, Y0 - 10, (vi ? "nửa trái: " : "left half: ") + m.left));
      out.push(tx("lab", X0 + 3 * BW / 4, Y0 - 10, (vi ? "nửa phải: " : "right half: ") + (v.n - m.left)));
      out.push(tx("lab", X0 + BW / 2, Y0 + BH + 22, (vi ? "thời điểm " : "time ") + v.time));
      return out.join("");
    },
  };
})());

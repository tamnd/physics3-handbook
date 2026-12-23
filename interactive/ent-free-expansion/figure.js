/* T1, chapter 8, fig:ent-free-expansion. One mole of an ideal gas at 300 K grows to r times its volume in a room at 300 K
   and gives out the share s of the largest work, R T ln r. Left: the cylinder, 28 units long for the first volume, with
   the push on the piston as an arrow. Right: the changes of the entropy of the gas and the room, and the entropy made.
   At s = 0 and s = 100 % the bars are those of the still picture, figs/T1/t1-08-free-expansion.py. */
phbFigure("ent-free-expansion", (function () {
  var R = 8.314462618, T0 = 300;
  var W = 380, H = 214, Y0 = 112, HALF = 78, X0 = 232, BW = 36, HI = 12, L0 = 32;

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }
  function rc(c, x, y, w, h) {
    return '<rect class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '"/>';
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gas = R * Math.log(v.r), s = v.s / 100, say;
      if (v.r < 1.05) say = "still";
      else if (v.s < 1) say = "valve";
      else if (v.s > 99) say = "slow";
      else say = "part";
      return { gas: gas, room: -s * gas, made: (1 - s) * gas, work: s * T0 * gas, lost: (1 - s) * T0 * gas, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rc("bg", 0, 0, W, H)];
      var names = vi ? ["khí", "phòng", "sinh ra"] : ["gas", "room", "made"];
      function num(x) { return Math.abs(x) < 0.005 ? "0" : (x > 0 ? "+" : "") + t.num(x, 2); }
      // the cylinder, open for four first volumes
      var cx = 24, cy = 78, ch = 58, px = cx + L0 * v.r, a = 34 * v.s / 100;
      out.push(rc("fill-soft", cx, cy, L0 * v.r, ch));
      out.push(ln("axis", cx, cy, cx + 4 * L0 + 8, cy), ln("axis", cx, cy + ch, cx + 4 * L0 + 8, cy + ch),
        ln("axis", cx, cy, cx, cy + ch));
      out.push(ln("muted", cx + L0, cy + 2, cx + L0, cy + ch - 2));
      out.push(rc("fill-ink", px, cy + 1, 4, ch - 2));
      if (a > 1.5) {
        var y = cy + ch / 2, x1 = px + 6 + a;
        out.push(ln("path", px + 4, y, x1, y), ln("path", x1, y, x1 - 5, y - 4), ln("path", x1, y, x1 - 5, y + 4));
      }
      out.push(tx("lab", cx, 24, vi ? "Khí, 1 mol, 300 K" : "Gas, 1 mol, 300 K", "start"));
      out.push(tx("num", cx, cy - 8, vi ? "lúc đầu tới vạch nhạt" : "at first up to the pale line", "start"));
      out.push(tx("lab", cx, cy + ch + 24, (vi ? "công " : "work ") + t.num(m.work, 0) + " J", "start"));
      out.push(tx("lab a", cx, cy + ch + 42, (vi ? "bị mất " : "lost ") + t.num(m.lost, 0) + " J", "start"));
      // the bars
      out.push(tx("lab", X0 - 26, 18, "Δ" + it("S") + " (J/K)", "start"));
      out.push(ln("axis", X0, Y0 - HALF, X0, Y0 + HALF));
      [-1, 0, 1].forEach(function (k) {
        out.push(ln("tick", X0 - 4, Y0 - k * HALF, X0, Y0 - k * HALF),
          tx("num", X0 - 6, Y0 - k * HALF + 3.5, t.num(k * HI, 0), "end"));
      });
      [m.gas, m.room, m.made].forEach(function (s, i) {
        var x = X0 + 8 + i * (BW + 9), h = HALF * Math.abs(s) / HI, up = i !== 1;
        out.push(rc(i === 2 ? "fill-a" : "fill-soft", x, up ? Y0 - h : Y0, BW, h));
        out.push(tx(i === 2 ? "lab a" : "lab", x + BW / 2, up ? Y0 - h - 5 : Y0 + h + 13, num(s)));
        out.push(tx("num", x + BW / 2, up ? Y0 + 13 : Y0 - 6, names[i]));
      });
      out.push(ln("axis", X0, Y0, X0 + 3 * (BW + 9) + 6, Y0));
      return out.join("");
    },
  };
})());

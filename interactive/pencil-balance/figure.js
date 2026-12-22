/* F2, chapter 5, fig:bdg-pencil. Finding the centre of mass of the phone with a round pencil, drawn from a rule, not
   simulated. The phone, 160 mm long, lies in its bag from 20 mm to 180 mm below the top of the bag, and the centre of
   mass of phone and bag is at 96 mm, 4 mm above the middle (the value of sec:bdg-dominant). The reader slides the phone
   along a fixed pencil: the slider x is the distance of the line of contact from the top of the bag. The weight acts at
   the centre of mass, so the phone tips toward the side of the pencil on which the centre of mass lies, until its end
   touches the table. Near the balance the friction of the bag and the width of the contact hold it, and the phone stays
   balanced while the contact is within +-2 mm of the centre of mass: the spread that sets u(d) = 2 mm/sqrt(3). */
phbFigure("pencil-balance", (function () {
  var W = 360, H = 164, PX = 180, YC = 96, R = 7, S = 1.2;    // the pencil at PX, the line of contact at height YC
  var BAG = 188, P0 = 20, P1 = 180, CM = 96, HOLD = 2, THICK = 12; // the bag, the phone and the centre of mass, mm
  var TABLE = YC + 2 * R;
  function f(x) { return Number(x).toFixed(2); }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function ln(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.x, off = CM - x;          // how far the centre of mass lies beyond the contact, toward the bottom of the bag
      return {
        x: x, beyond: off, dist: Math.abs(off),
        say: Math.abs(off) <= HOLD ? "balance" : off > 0 ? "tips-bottom" : "tips-top",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      // the table and the pencil, which do not move
      out.push('<rect class="ground" x="4" y="' + f(TABLE) + '" width="' + (W - 8) + '" height="8"/>');
      out.push('<circle class="body" cx="' + f(PX) + '" cy="' + f(YC + R) + '" r="' + R + '"/>');
      // the bag in its own frame: mm along the bag from its top, at the screen x = PX + S (mm - x)
      function sx(mm) { return PX + S * (mm - m.x); }
      // tipping turns the bag about the contact until its lower end touches the table
      var ang = 0;
      if (m.say !== "balance") {
        var reach = m.beyond > 0 ? S * (BAG - m.x) : S * m.x;
        ang = (m.beyond > 0 ? 1 : -1) * Math.asin(Math.min(1, (TABLE - YC) / reach)) * 180 / Math.PI;
      }
      var g = ['<g transform="rotate(' + f(ang) + " " + f(PX) + " " + f(YC) + ')">'];
      g.push('<rect class="body" x="' + f(sx(0)) + '" y="' + f(YC - THICK) + '" width="' + f(S * BAG) + '" height="' +
        THICK + '" rx="3"/>');
      g.push('<rect class="fill-grid" x="' + f(sx(P0)) + '" y="' + f(YC - THICK + 3) + '" width="' + f(S * (P1 - P0)) +
        '" height="' + (THICK - 6) + '"/>');
      // the band of +-2 mm around the centre of mass in which the phone stays balanced
      g.push('<rect class="fill-soft" x="' + f(sx(CM - HOLD)) + '" y="' + f(YC - THICK) + '" width="' + f(S * 2 * HOLD) +
        '" height="' + THICK + '"/>');
      // the centre of mass, a cross
      var cy = YC - THICK / 2;
      g.push(ln("force", sx(CM) - 4, cy - 4, sx(CM) + 4, cy + 4), ln("force", sx(CM) - 4, cy + 4, sx(CM) + 4, cy - 4));
      // a scale in mm along the bag, from its top
      for (var mm = 0; mm <= 180; mm += 20) {
        g.push(ln("tick", sx(mm), YC - THICK - 4, sx(mm), YC - THICK));
        g.push(tx("num", sx(mm), YC - THICK - 7, String(mm)));
      }
      g.push("</g>");
      out.push(g.join(""));
      // the weight, straight down from the centre of mass where the tipping has taken it
      var a = ang * Math.PI / 180, dx = sx(CM) - PX, dy = cy - YC;
      var wx = PX + dx * Math.cos(a) - dy * Math.sin(a), wy = YC + dx * Math.sin(a) + dy * Math.cos(a);
      out.push(ln("force", wx, wy, wx, wy + 34));
      out.push('<path class="force head" d="M' + f(wx - 4) + "," + f(wy + 28) + " L" + f(wx) + "," + f(wy + 36) + " L" +
        f(wx + 4) + "," + f(wy + 28) + ' Z"/>');
      out.push(tx("lab", wx + 6, wy + 32, it("m") + it("g"), "start"));
      // the words
      out.push(tx("lab", 8, 16, vi ? "Khoảng cách của bút chì từ đỉnh túi: " + it("x") + " = " + t.num(m.x, 1) + " mm" :
        "Pencil at " + it("x") + " = " + t.num(m.x, 1) + " mm from the top of the bag", "start"));
      var word = m.say === "balance" ? (vi ? "cân bằng" : "balances") :
        m.beyond > 0 ? (vi ? "nghiêng về phía đáy túi" : "tips toward the bottom of the bag") :
          (vi ? "nghiêng về phía đỉnh túi" : "tips toward the top of the bag");
      out.push(tx(m.say === "balance" ? "lab a" : "lab", 8, 32, (vi ? "Điện thoại " : "The phone ") + word, "start"));
      out.push(tx("num", 8, H - 12, vi ? "dấu chéo: khối tâm, 96 mm; dải: ±2 mm quanh nó" :
        "cross: centre of mass, 96 mm; band: ±2 mm around it", "start"));
      return out.join("");
    },
  };
})());

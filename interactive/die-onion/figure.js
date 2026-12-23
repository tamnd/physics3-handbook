/* A1, chapter 9, fig:die-stages. The burning stages of a massive star as a clock, from Table I of Woosley, Heger and
   Weaver 2002 (woosley2002, data/A1/burning-stages), as the still program figs/A1/a1-09-stages.py: for each of the
   four stars of the table, 13, 15, 20 and 25 M_sun at birth, the six stages hydrogen, helium, carbon, neon, oxygen
   and silicon, with the temperature T_c and the density rho_c at the centre, the luminosity L, the radius R and the
   time the stage lasts, as the table gives them (Myr, kyr, yr, or d for days of 1/365.25 yr). The numbers are copied
   from extract/burning-stages.csv by /root/physics3/a1ch09/helper-int/subsample.py on server3 (not in the
   repository).
   The reader chooses the star and moves the clock c: the time left until the end of silicon burning is 10^-c years,
   from 10^7.5 = 3.2e7 years on the left to 10^-4 years, 53 minutes, on the right; a log slider, because the stages
   last from millions of years down to hours. A simplification: the table gives the stages one after the other with
   no gaps between them (the contraction of the core between two stages is counted in neither), so the time left at
   the start of a stage is the sum of the durations of it and of the stages after it, and the stage at a time left
   tau is the one whose span holds tau. Before the start of hydrogen burning (13 to 25 M_sun: 1.62e7 to 7.54e6 years
   before the end) the model shows the start of hydrogen burning and says that the clock has not started.
   The top panel is a log axis of the time left, with the six stages as bars laid end to end, counted backwards from
   the end; the last bar, silicon, runs to the end at time 0, off the right edge. The line marks the present. The
   table below gives each fuel, its time, T_c and rho_c, with the present stage in the accent colour. On the right,
   the core as an onion, not to scale: the layers made so far, from the hydrogen envelope inwards (helium; carbon and
   oxygen; oxygen, neon and magnesium; silicon and sulphur), and at the centre the region that burns now, with the
   fuel and its products (silicon burns to iron at the end). The model gives the stage (n = 1 to 6), T_c (in millions
   of K), rho_c and its log10, L and R of the table row, the durations of all six stages in years (and of silicon in
   days), and the time left in words. At the start values, 15 M_sun with 10^7 years left, the star burns hydrogen. */
phbFigure("die-onion", (function () {
  var W = 640, H = 380;
  var AX0 = 40, AX1 = 604, BY = 62, BH = 20;               // the time axis (px) and its bar
  var C_MIN = -7.5, C_MAX = 4;                              // the clock: 10^7.5 years to 10^-4 years left
  var MASSES = [13, 15, 20, 25];
  var DAY = 1 / 365.25, HOUR = DAY / 24;
  // the rows of Table I: stage, T_c (K), rho_c (kg/m^3), mass (M_sun), L (L_sun), R (R_sun), duration, unit
  var TAB = {
    13: [
      ["H", 3.44e7, 6.66e3, 12.9, 1.83e4, 6.24, 13.5, "Myr"],
      ["He", 1.72e8, 1.73e6, 12.4, 2.60e4, 359, 2.67, "Myr"],
      ["C", 8.15e8, 3.13e8, 11.4, 6.06e4, 665, 2.82, "kyr"],
      ["Ne", 1.69e9, 1.08e10, 11.4, 6.44e4, 690, 0.341, "yr"],
      ["O", 1.89e9, 8.19e9, 11.4, 6.45e4, 691, 4.77, "yr"],
      ["Si", 3.28e9, 4.83e10, 11.4, 6.45e4, 692, 17.8, "d"]],
    15: [
      ["H", 3.53e7, 5.81e3, 14.9, 2.80e4, 6.75, 11.1, "Myr"],
      ["He", 1.78e8, 1.39e6, 14.3, 4.13e4, 461, 1.97, "Myr"],
      ["C", 8.34e8, 2.39e8, 12.6, 8.33e4, 803, 2.03, "kyr"],
      ["Ne", 1.63e9, 7.24e9, 12.6, 8.65e4, 821, 0.732, "yr"],
      ["O", 1.94e9, 6.66e9, 12.6, 8.66e4, 821, 2.58, "yr"],
      ["Si", 3.34e9, 4.26e10, 12.6, 8.65e4, 821, 18.3, "d"]],
    20: [
      ["H", 3.69e7, 4.53e3, 19.7, 6.26e4, 8.03, 8.13, "Myr"],
      ["He", 1.88e8, 9.68e5, 18.6, 1.02e5, 649, 1.17, "Myr"],
      ["C", 8.70e8, 1.70e8, 14.7, 1.43e5, 1070, 0.976, "kyr"],
      ["Ne", 1.57e9, 3.10e9, 14.7, 1.47e5, 1090, 0.599, "yr"],
      ["O", 1.98e9, 5.55e9, 14.7, 1.47e5, 1090, 1.25, "yr"],
      ["Si", 3.34e9, 4.26e10, 14.7, 1.47e5, 1090, 11.5, "d"]],
    25: [
      ["H", 3.81e7, 3.81e3, 24.5, 1.10e5, 9.17, 6.70, "Myr"],
      ["He", 1.96e8, 7.62e5, 19.6, 1.82e5, 1030, 0.839, "Myr"],
      ["C", 8.41e8, 1.29e8, 12.5, 2.45e5, 1390, 0.522, "kyr"],
      ["Ne", 1.57e9, 3.95e9, 12.5, 2.46e5, 1400, 0.891, "yr"],
      ["O", 2.09e9, 3.60e9, 12.5, 2.46e5, 1400, 0.402, "yr"],
      ["Si", 3.65e9, 3.01e10, 12.5, 2.46e5, 1400, 0.733, "d"]]
  };
  var UNIT = { Myr: 1e6, kyr: 1e3, yr: 1, d: DAY };
  var KEYS = ["h", "he", "c", "ne", "o", "si"];
  var FUEL = [["hydrogen", "hiđrô"], ["helium", "heli"], ["carbon", "cacbon"], ["neon", "neon"], ["oxygen", "ôxi"],
    ["silicon", "silic"]];
  // the layers of the onion, from the outside in, and their radii (px, not to scale)
  var LAYERS = ["H", "He", "C, O", "O, Ne, Mg", "Si, S", "Fe"];
  var RR = [96, 74, 56, 41, 28, 16];
  var CORE = [0, 1, 2, 3, 3, 4];                           // the innermost layer made, during each stage
  var BURN = ["H → He", "He → C, O", "C → Ne, Mg", "Ne → O, Mg", "O → Si, S", "Si → Fe"];   // the fuel and its products
  var SUP = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹", "-": "⁻" };

  function mark(s, vi) { return vi ? s.replace(".", ",") : s; }
  function grp(x) { var s = String(Math.round(x)); return Math.abs(x) >= 1e4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, " ") : s; }
  function sig(x, n, vi) {
    var s = x.toPrecision(n);
    if (s.indexOf("e") >= 0) s = String(Number(s));
    return mark(s, vi);
  }
  // a × 10^e with three figures and superscript digits
  function sci(x, vi) {
    var e = Math.floor(Math.log10(x) + 1e-12), a = (x / Math.pow(10, e)).toFixed(2);
    if (a === "10.00") { a = "1.00"; e += 1; }
    return mark(a, vi) + " × 10" + String(e).split("").map(function (c) { return SUP[c]; }).join("");
  }
  // a time in years, in words: millions of years, years, days, hours or minutes
  function span(y, vi) {
    if (y >= 1e6) return sig(y / 1e6, 3, vi) + (vi ? " triệu năm" : " million years");
    if (y >= 1e4) return grp(Number(y.toPrecision(3))) + (vi ? " năm" : " years");
    if (y >= 1) return sig(y, 3, vi) + (vi ? " năm" : " years");
    if (y >= DAY) return sig(y / DAY, 3, vi) + (vi ? " ngày" : " days");
    if (y >= HOUR) return sig(y / HOUR, 3, vi) + (vi ? " giờ" : " hours");
    return sig(y / HOUR * 60, 3, vi) + (vi ? " phút" : " minutes");
  }
  // a duration as the table gives it, in words (long) or short for the table of the figure
  function dur(r, vi, short) {
    var x = r[6], u = r[7];
    if (u === "Myr") return mark(String(x), vi) + (vi ? " triệu năm" : short ? " Myr" : " million years");
    if (u === "kyr") return grp(Math.round(x * 1000)) + (short ? (vi ? " năm" : " yr") : vi ? " năm" : " years");
    if (u === "yr") return mark(String(x), vi) + (short ? (vi ? " năm" : " yr") : vi ? " năm" : " years");
    return mark(String(x), vi) + (vi ? " ngày" : " days");
  }

  function f(x) { return Number(x).toFixed(2); }
  function ln(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"' +
      (extra || "") + "/>";
  }
  function tx(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + f(x) + '" y="' + f(y) + '" text-anchor="' + (anchor || "middle") + '">' +
      s + "</text>";
  }
  function circ(c, x, y, r) { return '<circle class="' + c + '" cx="' + f(x) + '" cy="' + f(y) + '" r="' + f(r) + '"/>'; }
  function it(s) { return '<tspan class="it">' + s + "</tspan>"; }
  function sub(s) { return '<tspan class="sub" dy="3">' + s + '</tspan><tspan dy="-3">\u200b</tspan>'; }
  // the x of a time left of 10^lg years: the clock c = -lg, from C_MIN on the left to C_MAX on the right
  function XL(lg) { return AX0 + (-lg - C_MIN) / (C_MAX - C_MIN) * (AX1 - AX0); }

  // the stages of a star: the rows, the durations in years and the time left at the start of each
  function star(k) {
    var m0 = MASSES[Math.max(1, Math.min(4, Math.round(k))) - 1], rows = TAB[m0];
    var d = rows.map(function (r) { return r[6] * UNIT[r[7]]; }), S = [], s = 0;
    for (var i = 5; i >= 0; i--) { s += d[i]; S[i] = s; }
    S[6] = 0;
    return { m0: m0, rows: rows, d: d, S: S };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var st = star(v.star), tau = Math.pow(10, -v.c), before = tau > st.S[0], i = 0;
      if (before) tau = st.S[0];
      while (i < 5 && tau <= st.S[i + 1]) i++;
      var r = st.rows[i];
      return {
        m0: st.m0, stage: i, n: i + 1, Tc: r[1] / 1e6, rho: r[2], lrho: Math.log10(r[2]), L: r[4], R: r[5],
        mass: r[3], left: tau,
        frac: (st.S[i] - tau) / st.d[i],
        d_H: st.d[0], d_He: st.d[1], d_C: st.d[2], d_Ne: st.d[3], d_O: st.d[4], d_Si: st.d[5], dSi_d: st.rows[5][6],
        S0: st.S[0], start_left: st.S[i],
        left_en: span(tau, false), left_vi: span(tau, true), S0_en: span(st.S[0], false), S0_vi: span(st.S[0], true),
        dur_en: dur(r, false, false), dur_vi: dur(r, true, false),
        Tc_en: sci(r[1], false), Tc_vi: sci(r[1], true), rho_en: sci(r[2], false), rho_vi: sci(r[2], true),
        fuel_en: FUEL[i][0], fuel_vi: FUEL[i][1],
        say: before ? "before" : KEYS[i],
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var st = star(v.star), i, k;

      // the time axis: the six stages end to end, counted backwards from the end of silicon burning
      out.push(tx("lab", AX0, 18, (vi ? "Sao " : "Star of ") + m.m0 + " " + it("M") + sub("⊙") + ": " +
        (vi ? "thời gian còn lại đến khi silic cháy hết, thang lôgarit" : "the time left until the end of silicon burning, on a log scale"), "start"));
      for (i = 0; i < 6; i++) {
        var xa = Math.max(AX0, XL(Math.log10(st.S[i]))), xb = i < 5 ? XL(Math.log10(st.S[i + 1])) : AX1;
        var cls = i < m.stage ? "fill-soft" : i === m.stage && m.say !== "before" ? "soft" : "fill-grid";
        out.push('<rect class="' + cls + '" x="' + f(xa) + '" y="' + BY + '" width="' + f(Math.max(0.8, xb - xa)) +
          '" height="' + BH + '"/>');
        out.push('<rect class="muted" x="' + f(xa) + '" y="' + BY + '" width="' + f(Math.max(0.8, xb - xa)) +
          '" height="' + BH + '"/>');
        var sym = st.rows[i][0], xm = (xa + xb) / 2;
        out.push(tx(i === m.stage && m.say !== "before" ? "lab a" : "lab", xm, BY - 6, sym));
      }
      out.push(tx("num", AX1 + 4, BY + BH / 2 + 3.5, "→ 0", "start"));
      var TICKS = [[7, "10 Myr", "10⁷ năm"], [6, "1 Myr", "10⁶ năm"], [3, "1000 yr", "1000 năm"],
        [0, "1 yr", "1 năm"], [Math.log10(DAY), "1 day", "1 ngày"], [Math.log10(HOUR), "1 hour", "1 giờ"]];
      out.push(ln("axis", AX0, BY + BH + 4, AX1, BY + BH + 4));
      TICKS.forEach(function (q) {
        var x = XL(q[0]);
        out.push(ln("tick", x, BY + BH + 4, x, BY + BH + 8), tx("num", x, BY + BH + 19, vi ? q[2] : q[1]));
      });
      // the present
      var xp = XL(Math.log10(m.left));
      out.push(ln("path", xp, BY - 18, xp, BY + BH + 4, ' style="stroke-width:1.5"'));
      out.push(circ("dot-a", xp, BY + BH / 2, 4));
      out.push(tx("lab a", Math.min(Math.max(xp, AX0 + 60), AX1 - 60), BY - 22,
        vi ? "còn " + m.left_vi : m.left_en + " left"));

      // the table of the stages
      var TX = [20, 172, 250, 336], TY = 150;
      out.push(tx("num", TX[0], TY, vi ? "nhiên liệu" : "fuel", "start"), tx("num", TX[1], TY, vi ? "kéo dài" : "lasts", "end"),
        tx("num", TX[2], TY, it("T") + sub("c") + " (K)", "end"), tx("num", TX[3], TY, it("ρ") + sub("c") + " (kg/m³)", "end"));
      out.push(ln("grid", TX[0], TY + 6, TX[3], TY + 6));
      for (i = 0; i < 6; i++) {
        var r = st.rows[i], y = TY + 24 + 21 * i, c = i === m.stage && m.say !== "before" ? "lab a" : "lab";
        out.push(tx(c, TX[0], y, vi ? FUEL[i][1] : FUEL[i][0], "start"), tx(c, TX[1], y, dur(r, vi, true), "end"),
          tx(c, TX[2], y, sci(r[1], vi), "end"), tx(c, TX[3], y, sci(r[2], vi), "end"));
      }
      var y2 = TY + 24 + 21 * 6 + 8, rr = st.rows[m.stage];
      out.push(tx("num", TX[0], y2, (vi ? "Lúc này: " : "Now: ") + it("L") + " = " + grp(rr[4]) + " " + it("L") + sub("⊙") +
        ", " + it("R") + " = " + mark(String(rr[5]), vi) + " " + it("R") + sub("⊙") + ", " + it("M") + " = " +
        mark(String(rr[3]), vi) + " " + it("M") + sub("⊙"), "start"));
      out.push(tx("num", TX[0], y2 + 16, vi ? "Bảng I của Woosley, Heger và Weaver (2002)" :
        "Table I of Woosley, Heger and Weaver (2002)", "start"));

      // the onion: the layers made so far, and the region that burns now
      var cx = 450, cy = 238, top = m.say === "before" ? 0 : CORE[m.stage];
      out.push(tx("lab", cx, 118, vi ? "lõi lúc này" : "the core now"));
      out.push(tx("num", cx, 132, vi ? "không theo tỉ lệ" : "not to scale"));
      for (k = 0; k <= top; k++) {
        out.push(circ(k % 2 ? "fill-grid" : "bg", cx, cy, RR[k]), circ("muted", cx, cy, RR[k]));
      }
      var rb = RR[top + 1], burn = m.say === "before" ? null : BURN[m.stage];
      if (burn) out.push(circ("soft", cx, cy, rb));
      for (k = 0; k <= top; k++) {
        var ly = cy - 84 + 22 * k, rm = (RR[k] + RR[k + 1]) / 2, dy = ly - cy;
        var px = cx + Math.sqrt(Math.max(0, rm * rm - dy * dy));
        out.push(ln("muted", px, ly, cx + 108, ly), circ("dot", px, ly, 1.6));
        out.push(tx("lab", cx + 112, ly + 4, LAYERS[k] + (k === 0 ? (vi ? " (lớp bao)" : " (envelope)") : ""), "start"));
      }
      if (burn) {
        if (rb >= 28) out.push(tx("lab a", cx, cy + 4, burn));   // the silicon core is too small for its label
        out.push(tx("num", cx, cy + RR[0] + 18, (vi ? "đang cháy ở tâm: " : "burning at the centre: ") +
          (vi ? m.fuel_vi : m.fuel_en) + ", " + burn));
      } else {
        out.push(tx("num", cx, cy + RR[0] + 18, vi ? "chưa bắt đầu đốt hiđrô" : "hydrogen burning has not begun"));
      }
      return out.join("");
    },
  };
})());

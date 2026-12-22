---
title: Lời giải
source: content/A1-astronomy/06-distances-to-the-stars/solutions.md
source_hash: "eb675378"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dst-luminosity
1. $m_V - M_V = 5{,}0$, nên $\log_{10}(d/\qty{10}{pc}) = 1$ và $d = \qty{100}{pc}$.
2. Ngôi sao ở 5 pc trông sáng hơn. Môđun của nó là $5 \log_{10} 0{,}5 = -1{,}5$ và môđun của ngôi kia là $5 \log_{10} 5 = 3{,}5$, nên nó sáng hơn 5 cấp sao, gấp 100 lần về thông lượng. Gần hơn mười lần luôn cho 5 cấp sao.
3. $10^{0{,}4 \times (4{,}81 + 0{,}2)} = 10^{2{,}00} = 100$ lần, xấp xỉ.
4. Quá lớn. Bụi làm ngôi sao trông mờ hơn, nên $m_V - M_V$ lớn hơn 1 cấp sao, và khoảng cách lớn quá $10^{1/5} = 1{,}58$ lần.
:::

## Bài tập

::: answer exr:dst-vega
(a) $\qty{7.679}{pc}$, tức $\qty{25.04}{ly}$. (b) $m_V - M_V = -0{,}574$ và $M_V = 0{,}604$. (c) Khoảng 48 lần.
:::

::: solution exr:dst-vega
(a) $d = 1/0{,}13023 = \qty{7.679}{pc}$, và $7{,}6787 \times 3{,}2616 = \qty{25.04}{ly}$. (b) Theo @eq:dst-distance-modulus, $m_V - M_V = 5 \log_{10} 0{,}7679 = -0{,}574$, nên $M_V = 0{,}03 + 0{,}574 = 0{,}604$. Sai số của thị sai cho $2{,}17 \times 0{,}00036/0{,}13023 = 0{,}006$ cấp sao. (c) Theo @eq:dst-absolute-luminosity, $L_V/L_{V,\odot} = 10^{-0{,}4 \times (0{,}604 - 4{,}81)} = 10^{1{,}683} = 48$. Vega phát ra ánh sáng trong dải $V$ gấp khoảng 48 lần Mặt Trời.
:::

::: answer exr:dst-sun-limit
(a) $\qty{17.3}{pc}$. (b) $m_V = 0{,}38$. (c) $m_V = 13{,}0$; không.
:::

::: solution exr:dst-sun-limit
(a) Mặt Trời ở đúng giới hạn khi $6 - 4{,}81 = 5 \log_{10}(d/\qty{10}{pc})$, nên $d = \qty{10}{pc} \times 10^{1{,}19/5} = \qty{17.3}{pc}$. Đó là chỗ đường thẳng của @fig:dst-exr-sun-limit cắt đường đứt nét. Phần lớn các sao của @fig:dst-neighbourhood ở gần hơn khoảng cách này, vậy mà phần lớn chúng quá mờ để thấy, vì chúng phát ra ít ánh sáng hơn Mặt Trời. (b) $m_V = 4{,}81 + 5 \log_{10} 0{,}130 = 4{,}81 - 4{,}43 = 0{,}38$. Từ Proxima, Mặt Trời sẽ là một trong những ngôi sao sáng nhất của bầu trời, gần như Procyon. (c) $m_V = 4{,}81 + 5 \log_{10} 43{,}3 = 4{,}81 + 8{,}18 = 13{,}0$. Đó là 7 cấp sao quá giới hạn của mắt, nên một con mắt ở Deneb không thể thấy Mặt Trời. Theo @eq:tel-gain, một kính thiên văn phải hơn đồng tử $\qty{7}{mm}$ 7 cấp sao, nên nó cần độ mở $\qty{7}{mm} \times 10^{7/5} = \qty{18}{cm}$.
:::

::: answer exr:dst-alpha-cen
(a) $\qty{1.346}{pc}$ và $-4{,}35$. (b) $M_V = 4{,}34$ cho A và $5{,}68$ cho B. (c) A phát ra gấp 1,54 lần và B gấp 0,45 lần Mặt Trời; A phát ra gấp 3,4 lần B. (d) $4{,}06$ theo cả hai cách.
:::

::: solution exr:dst-alpha-cen
(a) $d = 1/0{,}7430 = \qty{1.346}{pc}$, và $5 \log_{10} 0{,}1346 = -4{,}35$. (b) $M_V = -0{,}01 + 4{,}35 = 4{,}34$ cho A và $M_V = 1{,}33 + 4{,}35 = 5{,}68$ cho B. (c) $10^{-0{,}4 \times (4{,}34 - 4{,}81)} = 10^{0{,}188} = 1{,}54$ cho A, và $10^{-0{,}4 \times (5{,}68 - 4{,}81)} = 10^{-0{,}348} = 0{,}45$ cho B. Tỉ số là $10^{0{,}4 \times 1{,}34} = 3{,}4$, bằng tỉ số các thông lượng biểu kiến, vì hai sao ở cùng một khoảng cách. A sáng hơn Mặt Trời một chút và B mờ hơn một chút. (d) Từ cặp sao, $M_V = -0{,}29 + 4{,}35 = 4{,}06$. Từ A và B, @eq:tel-sum cho
$$ M_V = -2.5 \log_{10} \left( 10^{-0.4 \times 4.34} + 10^{-0.4 \times 5.68} \right) = -2.5 \log_{10} (0.0183 + 0.0053) = 4.06 . $$
Hai cách khớp nhau, vì môđun cộng cùng một số vào mọi cấp sao của cặp sao.
:::

::: answer exr:dst-antares
(a) $\qty{170}{pc}$, giữa $\qty{145}{pc}$ và $\qty{204}{pc}$. (b) Không: $+35$ và $-25$ pc. (c) $M_V = -5{,}09$, giữa $-4{,}75$ và $-5{,}49$. (d) Quy tắc cho $\pm 0{,}37$; độ trải thật là $+0{,}34$ và $-0{,}40$.
:::

::: hint exr:dst-antares
(b) Đọc ba khoảng cách trên đường cong của @fig:dst-exr-antares. Đường cong đó có phải là đường thẳng không?
:::

::: solution exr:dst-antares
(a) $d = 1000/5{,}89 = \qty{169.8}{pc}$, $1000/6{,}89 = \qty{145.1}{pc}$ và $1000/4{,}89 = \qty{204.5}{pc}$. (b) Khoảng này trải $\qty{34.7}{pc}$ phía trên giá trị giữa và $\qty{24.7}{pc}$ phía dưới. Đường cong $d = 1/\varpi$ bị uốn, và nó dốc hơn ở các thị sai nhỏ, nên cùng một bước của $\varpi$ cho một bước lớn hơn của $d$ ở đó. (c) $M_V = 1{,}06 - 5 \log_{10} 16{,}98 = -5{,}09$; ở $\qty{145.1}{pc}$, $M_V = -4{,}75$; ở $\qty{204.5}{pc}$, $M_V = -5{,}49$. (d) $2{,}17 \times 1{,}00/5{,}89 = 0{,}37$, gần trung bình của $0{,}34$ và $0{,}40$. Quy tắc coi đường cong của @fig:dst-exr-antares là thẳng trên cả dải. Với sao Thiên Lang, sai số là 0,4 phần trăm của thị sai và dải hẹp; với Antares nó là 17 phần trăm, và độ uốn của đường cong lộ ra. Đây là lí do @sec:dst-gaia xử lí các sai số lớn cẩn thận hơn.
:::

::: answer exr:dst-dust
(a) $\qty{1000}{pc}$. (b) $\qty{631}{pc}$; đáp số (a) lớn quá 1,58 lần. (c) $\qty{718}{pc}$.
:::

::: hint exr:dst-dust
(b) Khi có bụi, $m_V - M_V = 5 \log_{10}(d/\qty{10}{pc}) + A_V$. (c) Thay $A_V = a\,d$ vào cùng phương trình đó. Thử $d = \qty{700}{pc}$ và $d = \qty{750}{pc}$, xem mỗi giá trị rơi về phía nào của 10, rồi chia đôi khoảng cách giữa chúng.
:::

::: solution exr:dst-dust
(a) $5 \log_{10}(d/\qty{10}{pc}) = 10{,}0$ cho $d = \qty{10}{pc} \times 10^2 = \qty{1000}{pc}$. (b) Bụi cộng $A_V$ vào cấp sao biểu kiến và do đó vào $m_V - M_V$:
$$ m_V - M_V = 5 \log_{10} \frac{d}{\qty{10}{pc}} + A_V . $$
Khi đó $5 \log_{10}(d/\qty{10}{pc}) = 9{,}0$ và $d = \qty{10}{pc} \times 10^{1{,}8} = \qty{631}{pc}$. Đáp số của (a) lớn quá $10^{0{,}2} = 1{,}58$ lần. (c) Một quãng đường $d$ kiloparsec làm mờ ánh sáng $a\,d$ cấp sao, nên $A_V = a\,d$, và phương trình của (b) trở thành $5 \log_{10}(d/\qty{10}{pc}) + a\,d = 10{,}0$. Nó không có nghiệm dưới dạng đóng. Ở $\qty{700}{pc}$ vế trái là $9{,}226 + 0{,}700 = 9{,}93$, và ở $\qty{750}{pc}$ nó là $9{,}375 + 0{,}750 = 10{,}13$. Đáp số nằm giữa, ở khoảng $\qty{718}{pc}$, nơi $9{,}281 + 0{,}718 = 10{,}00$. Đây là chỗ đường cong đứt nét của @fig:dst-exr-dust cắt đường ngang. Đáp số của (a) lớn quá 1,39 lần.
:::

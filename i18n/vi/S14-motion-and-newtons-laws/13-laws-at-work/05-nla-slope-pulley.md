---
title: "Khối vật trên mặt dốc và vật treo"
source: content/S14-motion-and-newtons-laws/13-laws-at-work/05-nla-slope-pulley.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Đặt khối vật của @sec:nla-table-pulley lên tấm ván dốc, với ròng rọc ở đỉnh dốc. Giờ dây chạy lên dọc mặt dốc, vòng qua ròng rọc, rồi thả xuống vật treo. Hai lực kéo chống lại nhau: mặt dốc kéo khối xuống dọc theo nó, còn vật treo kéo khối lên. Khối sẽ đi theo chiều nào? Câu trả lời phụ thuộc vào hai khối lượng, vào mặt dốc và vào lực ma sát, và có ba trường hợp.

## Đi lên, đi xuống hay đứng yên

@fig:nla-slope-pulley vẽ ba trường hợp cho khối vật khối lượng $m_1$ trên mặt dốc có chiều cao $h$, cạnh đáy $d$ và chiều dài $L$. Các điều kiện như ở @sec:nla-table-pulley vẫn đúng: dây nhẹ, không giãn và luôn căng, ròng rọc nhẹ và trơn, và không có lực cản của không khí. Dây chạy song song với mặt dốc, nên lực kéo của dây cũng nằm dọc theo mặt dốc.

Như ở @sec:frc-slope-parts, trọng lượng của khối có thành phần $F_\parallel = m_1 g h / L$ hướng xuống dốc và thành phần $F_\perp = m_1 g d / L$ hướng vào mặt dốc (@eq:frc-parts). Phản lực pháp tuyến cân bằng $F_\perp$, nên $F_N = F_\perp$, và lực ma sát nghỉ cực đại là $\mu_s F_\perp$. Khi cả hai vật đứng yên, dây kéo khối lên dọc mặt dốc với lực bằng trọng lượng $m_2 g$ của vật treo.

So sánh $m_2 g$ với $F_\parallel$. Nếu $m_2 g$ lớn hơn $F_\parallel$ quá $\mu_s F_\perp$, vật treo kéo khối đi lên dốc, @fig:nla-slope-pulley (a). Nếu $F_\parallel$ lớn hơn $m_2 g$ quá $\mu_s F_\perp$, khối trượt xuống và nâng vật treo lên, (b). Ở giữa hai trường hợp ấy, lực ma sát nghỉ giữ cả hai vật đứng yên, (c). Chia cho $g$, và trường hợp đứng yên trở thành một dải khối lượng của vật treo:
$$ \frac{m_1 (h - \mu_s d)}{L} \le m_2 \le \frac{m_1 (h + \mu_s d)}{L} . $$ {#eq:nla-slope-rest}

Lực ma sát luôn chống lại chuyển động, hoặc chống lại lúc bắt đầu chuyển động. Vì vậy nó hướng xuống dốc ở trường hợp (a) và hướng lên dốc ở trường hợp (b). Ở trường hợp (c), nó hướng theo chiều nào giữ được khối. Khi $h/d$ nhỏ hơn $\mu_s$, vế trái của @eq:nla-slope-rest âm. Khi đó khối tự nằm yên trên mặt dốc, như ở @eq:frc-slip, và không bao giờ trượt xuống được.

::: figure fig:nla-slope-pulley {fig=s14-13-slope-pulley width=1 interactive=nla-slope-pulley}
Cùng một khối trên cùng một mặt dốc, với ba vật treo khác nhau. (a) Vật treo nặng kéo khối đi lên dốc. (b) Vật treo nhẹ bị kéo lên khi khối trượt xuống. (c) Ở giữa hai trường hợp ấy, lực ma sát nghỉ giữ cả hai vật đứng yên. Các mũi tên rỗng chỉ chuyển động. Ở mỗi trường hợp, hãy nhìn chiều của lực ma sát lên khối.
:::

## Gia tốc

Xét trường hợp (a). Cho khối một trục hướng lên dốc, và cho vật treo một trục hướng xuống. Khi đó $a$ dương có cùng nghĩa chuyển động với cả hai vật. Khi khối trượt, lực ma sát là $\mu_k F_\perp$, hướng xuống dốc. Định luật 2 viết cho từng vật cho
$$ F_T - F_\parallel - \mu_k F_\perp = m_1 a , \qquad m_2 g - F_T = m_2 a . $$

Cộng hai phương trình. Lực căng lại bị triệt tiêu, và
$$ a = \frac{m_2 g - F_\parallel - \mu_k F_\perp}{m_1 + m_2} , \qquad F_T = m_2 (g - a) . $$ {#eq:nla-slope}

Ở trường hợp (b), lực ma sát hướng lên dốc, nên $+\mu_k F_\perp$ thay cho $-\mu_k F_\perp$, và $a$ ra âm: khối trượt xuống. Ở trường hợp (c), $a = 0$ và $F_T = m_2 g$.

Hai trường hợp giới hạn kiểm tra @eq:nla-slope. Đặt mặt dốc nằm phẳng, để $h = 0$ và $d = L$: khi đó $F_\parallel = 0$, $F_\perp = m_1 g$, và ta lại có @eq:nla-table. Dựng mặt dốc thẳng đứng, để $h = L$ và $d = 0$: khi đó $F_\parallel = m_1 g$ và $F_\perp = 0$. Vậy không có ma sát, và $a = (m_2 - m_1) g / (m_1 + m_2)$, đúng là máy Atwood của @sec:nla-atwood.

::: example ex:nla-slope (Khối vật được kéo lên dốc)
Khối vật \qty{2.0}{kg} nằm trên tấm ván dốc có chiều cao $h = \qty{0.30}{m}$, cạnh đáy $d = \qty{0.40}{m}$ và chiều dài $L = \qty{0.50}{m}$. Sợi dây nhẹ chạy từ khối lên dọc mặt dốc, vắt qua ròng rọc nhẹ và trơn ở đỉnh dốc, tới vật treo \qty{1.8}{kg}. Tìm gia tốc và lực căng, trước hết khi không có ma sát, rồi với $\mu_k = 0{,}20$.

Dữ kiện: $m_1 = \qty{2.0}{kg}$, $m_2 = \qty{1.8}{kg}$, $h/L = 0{,}60$, $d/L = 0{,}80$, $g = \const{g}$. Khi có ma sát, ta còn có $\mu_s = 0{,}30$.

Ước lượng: vật treo kéo với khoảng \qty{18}{N}, còn mặt dốc kéo ngược lại khoảng \qty{12}{N}. Hợp lực gần \qty{6}{N} tác dụng lên gần \qty{4}{kg} cho gia tốc khoảng \qty{1.5}{m/s^2}. Lực ma sát khoảng \qty{3}{N} lấy đi một nửa số đó.

*Các lực.* Trọng lượng của khối là $m_1 g = \qty{19.62}{N}$, nên $F_\parallel = m_1 g h / L = \qty{11.772}{N}$ và $F_\perp = m_1 g d / L = \qty{15.696}{N}$. Trọng lượng của vật treo là $m_2 g = \qty{17.658}{N}$.

*Không có ma sát.* Theo @eq:nla-slope với $\mu_k = 0$,
$$ a = \frac{m_2 g - F_\parallel}{m_1 + m_2} = \frac{\qty{17.658}{N} - \qty{11.772}{N}}{\qty{3.8}{kg}} = \qty{1.549}{m/s^2} \approx \qty{1.55}{m/s^2} , $$
và $F_T = m_2 (g - a) = \qty{14.87}{N}$.

*Có ma sát.* Trước hết, khối có bắt đầu trượt không? Theo @eq:nla-slope-rest, khối đứng yên với vật treo từ \qty{0.72}{kg} đến \qty{1.68}{kg}, nên \qty{1.8}{kg} kéo được khối lên. Lực ma sát là $\mu_k F_\perp = \qty{3.1392}{N}$, hướng xuống dốc, và
$$ a = \frac{m_2 g - F_\parallel - \mu_k F_\perp}{m_1 + m_2} = \frac{\qty{17.658}{N} - \qty{11.772}{N} - \qty{3.1392}{N}}{\qty{3.8}{kg}} = \qty{0.7228}{m/s^2} \approx \qty{0.72}{m/s^2} . $$
Khi đó $F_T = m_2 (g - a) = \qty{1.8}{kg} \times (\qty{9.81}{m/s^2} - \qty{0.7228}{m/s^2}) = \qty{16.36}{N}$.

Đơn vị: mỗi lực chia cho một khối lượng cho $\mathrm{N/kg} = \mathrm{m/s^2}$; các tỉ số $h/L$ và $d/L$ không có đơn vị.

Kiểm tra: với khối, $F_T - F_\parallel - \mu_k F_\perp = \qty{1.446}{N}$, và $m_1 a = \qty{2.0}{kg} \times \qty{0.7228}{m/s^2} = \qty{1.446}{N}$. Vật treo nhẹ hơn khối nhưng vẫn thắng, vì mặt dốc đỡ một phần trọng lượng của khối. Lực ma sát làm $a$ giảm và $F_T$ tăng: vật treo rơi chậm hơn, nên dây giữ nhiều hơn trọng lượng của nó.
:::

::: figure fig:nla-slope-example {fig=s14-13-slope-example width=1}
Các giản đồ lực của @ex:nla-slope khi có ma sát, vẽ theo cùng một tỉ lệ. (a) Khối trên mặt dốc. (b) Các lực lên khối dọc theo mặt dốc, trên một đường thẳng và theo tỉ lệ lớn hơn. (c) Vật treo. Hãy so sánh lực kéo của dây với hai lực giữ khối lại.
:::

@fig:nla-slope-band vẽ cả ba trường hợp trên một đồ thị, cho khối của @ex:nla-slope với $\mu_s = 0{,}30$ và $\mu_k = 0{,}20$. Dưới \qty{0.72}{kg}, khối trượt xuống, và $a$ âm. Khi không có vật treo, khối tự trượt xuống với $a = \qty{-4.316}{m/s^2}$, như @sec:frc-on-a-slope tìm được cho gói hàng trên máng trượt. Từ \qty{0.72}{kg} đến \qty{1.68}{kg}, không vật nào chuyển động. Trên \qty{1.68}{kg}, khối đi lên dốc. Khi không có ma sát, dải đứng yên co lại thành một điểm, $m_2 = m_1 h / L = \qty{1.2}{kg}$.

::: figure fig:nla-slope-band {fig=s14-13-slope-band width=1}
Gia tốc theo chiều lên dốc của khối ở @ex:nla-slope, theo khối lượng vật treo, với $\mu_s = 0{,}30$ và $\mu_k = 0{,}20$. Đường cong nét đứt ứng với mặt dốc không ma sát. Hãy nhìn dải khối lượng mà ở đó cả hai vật đứng yên.
:::

Trong hình động của @fig:nla-slope-pulley, bạn đặt mặt dốc, hai khối lượng và các hệ số ma sát. Bạn thấy khối đi lên, đi xuống hay đứng yên.

::: check chk:nla-slope-pulley
1. Khi không có ma sát, vật treo nào giữ khối của @ex:nla-slope đứng yên?
2. Khối vật \qty{3.0}{kg} nằm trên mặt dốc nhẵn có chiều cao 3, cạnh đáy 4 và chiều dài 5. Sợi dây vắt qua ròng rọc ở đỉnh dốc nối khối với vật treo \qty{2.0}{kg}. Tìm gia tốc.
3. Vì sao lực ma sát lên khối hướng xuống dốc ở @ex:nla-slope, nhưng hướng lên dốc ở @fig:nla-slope-pulley (b)?
4. Xoay mặt dốc của @ex:nla-slope tới khi nó đứng thẳng. Bạn được máy nào, và nó chuyển động theo chiều nào?
5. Đọc @fig:nla-slope-band: với những vật treo nào thì cả hai vật đứng yên?
:::

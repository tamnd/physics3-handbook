---
title: "Khối vật trên mặt bàn và vật treo"
source: content/S14-motion-and-newtons-laws/13-laws-at-work/04-nla-table-pulley.md
source_hash: "c6a35738"
translator: agent
reviewed_by: ""
---

Đặt quyển sách lên mặt bàn và buộc vào nó một sợi dây. Vắt dây qua ròng rọc kẹp ở mép bàn, rồi treo một cái túi nhỏ vào đầu dây. Túi nhẹ thì quyển sách vẫn nằm yên. Cho đường vào túi, mỗi lần một thìa. Tới một tải nào đó, quyển sách bắt đầu trượt, rồi nhanh dần suốt quãng đường tới ròng rọc. Mục này tìm tải ấy và gia tốc sau lúc bắt đầu trượt, theo phương pháp ở @sec:nla-method.

## Hai vật, hai giản đồ

@fig:nla-table-pulley (a) vẽ cách bố trí: khối vật khối lượng $m_1$ trên mặt bàn nằm ngang và vật treo khối lượng $m_2$. Hai điều kiện giữ cho bài toán ngắn gọn. Dây nhẹ, không giãn và luôn căng, nên hai vật có gia tốc cùng độ lớn $a$ (@sec:nla-connected). Ròng rọc nhẹ và trơn, nên dây kéo mỗi vật với cùng lực căng $F_T$ (@sec:spr-tension). Lực cản của không khí lên hai vật quá nhỏ, có thể bỏ qua.

Vẽ giản đồ lực cho từng vật (@sec:trd-fbd), như ở @fig:nla-table-pulley (b) và (c). Bốn lực tác dụng lên khối. Trọng lượng $m_1 g$ kéo xuống, và mặt bàn đẩy lên với $F_N$. Dây kéo khối về phía ròng rọc với $F_T$, còn lực ma sát $F_f$ của mặt bàn ngược chiều chuyển động. Hai lực tác dụng lên vật treo: trọng lượng $m_2 g$ hướng xuống, và lực kéo $F_T$ của dây hướng lên.

Cho mỗi vật một trục riêng, dọc theo chuyển động của nó: hướng về phía ròng rọc với khối, và hướng xuống với vật treo. Khi đó $a$ dương có cùng nghĩa với cả hai vật, và một giá trị của $a$ thỏa mãn cả hai phương trình. Khối không chuyển động lên hay xuống, nên $F_N = m_1 g$. Khi khối trượt, lực ma sát là $F_f = \mu_k F_N = \mu_k m_1 g$ (@eq:frc-kinetic). Định luật 2, @eq:snd-second-law, viết cho từng vật, cho
$$ F_T - \mu_k m_1 g = m_1 a , \qquad m_2 g - F_T = m_2 a . $$ {#eq:nla-table-pair}

Cộng hai phương trình, lực căng bị triệt tiêu, vì nó kéo vật này về phía trước và vật kia về phía sau. Vậy
$$ a = \frac{(m_2 - \mu_k m_1)\,g}{m_1 + m_2} , \qquad F_T = m_2 (g - a) . $$ {#eq:nla-table}

Kết quả thứ nhất là định luật 2 cho hệ gồm cả hai vật (@sec:trd-systems). Trọng lượng của vật treo kéo hệ chuyển động, còn lực ma sát cản lại. Lực căng tác dụng giữa hai vật, nên nó không có mặt. Cả hai khối lượng đều chống lại sự thay đổi chuyển động, nên tổng $m_1 + m_2$ nằm ở mẫu số.

::: example ex:nla-table (Khối vật được vật treo kéo)
Khối vật \qty{2.0}{kg} trượt trên mặt bàn nằm ngang, hệ số ma sát giữa chúng là $\mu_k = 0{,}20$. Sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn nối khối với vật treo \qty{1.0}{kg}, @fig:nla-table-pulley. Tìm gia tốc và lực căng.

Dữ kiện: $m_1 = \qty{2.0}{kg}$, $m_2 = \qty{1.0}{kg}$, $\mu_k = 0{,}20$, $g = \const{g}$. Khối đã đang trượt, và dây không giãn.

Ước lượng: vật treo kéo với khoảng \qty{10}{N}, còn lực ma sát cản khoảng \qty{4}{N}. Hợp lực gần \qty{6}{N} tác dụng lên \qty{3}{kg} cho gia tốc khoảng \qty{2}{m/s^2}.

*Các lực.* Phản lực pháp tuyến là $F_N = m_1 g = \qty{19.62}{N}$, nên lực ma sát là $F_f = \mu_k F_N = \qty{3.924}{N}$. Trọng lượng của vật treo là $m_2 g = \qty{9.81}{N}$.

*Gia tốc.* Theo @eq:nla-table,
$$ a = \frac{(m_2 - \mu_k m_1)\,g}{m_1 + m_2} = \frac{(\qty{1.0}{kg} - 0.20 \times \qty{2.0}{kg}) \times \qty{9.81}{m/s^2}}{\qty{3.0}{kg}} = \qty{1.962}{m/s^2} \approx \qty{1.96}{m/s^2} . $$

*Lực căng.* Cũng theo @eq:nla-table,
$$ F_T = m_2 (g - a) = \qty{1.0}{kg} \times (\qty{9.81}{m/s^2} - \qty{1.962}{m/s^2}) = \qty{7.848}{N} \approx \qty{7.85}{N} . $$

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{m/s^2}$, và $\mathrm{kg} \times \mathrm{m/s^2}$ là niutơn.

Kiểm tra: khối thỏa mãn phương trình riêng của nó, vì $F_T - F_f = \qty{3.924}{N}$ và $m_1 a = \qty{2.0}{kg} \times \qty{1.962}{m/s^2} = \qty{3.924}{N}$. Lực căng nhỏ hơn trọng lượng của vật treo, vì vật treo nhanh dần hướng xuống. Hai trường hợp giới hạn (@sec:nla-method) cũng khớp. Không có ma sát thì $a = m_2 g / (m_1 + m_2) = \qty{3.27}{m/s^2}$. Khi khối gần như không có khối lượng, $a$ tiến tới $g$, và vật treo rơi tự do.
:::

::: figure fig:nla-table-pulley {fig=s14-13-table-pulley width=1 interactive=nla-table-pulley}
(a) Khối vật trên mặt bàn nằm ngang, nối với vật treo bằng sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn. (b) Giản đồ lực của khối và (c) giản đồ lực của vật treo, với các lực của @ex:nla-table vẽ theo cùng một tỉ lệ. Hãy so sánh lực kéo của dây với trọng lượng của vật treo.
:::

## Khi khối bắt đầu trượt

Các phương trình trên đúng khi khối đang trượt. Khi khối đứng yên, lực ma sát nghỉ thay cho lực ma sát trượt, và nó có thể lớn tới $\mu_s F_N$ (@eq:frc-static). Khi cả hai vật đứng yên, $a = 0$, nên dây giữ vật treo với $F_T = m_2 g$. Lực ma sát nghỉ lên khối cân bằng lực kéo này, cho tới giới hạn $\mu_s m_1 g$. Vậy khối bắt đầu trượt khi
$$ m_2 > \mu_s m_1 . $$ {#eq:nla-table-start}

Hai vế đều là khối lượng, và $g$ đã bị triệt tiêu, nên quy tắc này cũng đúng trên Mặt Trăng. Lấy khối của @ex:nla-table với $\mu_s = 0{,}30$. Khối bắt đầu trượt khi vật treo vượt quá $\mu_s m_1 = 0{,}30 \times \qty{2.0}{kg} = \qty{0.60}{kg}$.

@fig:nla-table-start theo dõi hệ khi vật treo nặng dần từ không. Tới \qty{0.60}{kg}, không vật nào chuyển động, và lực căng bằng trọng lượng của vật treo. Quá tải này, lực ma sát giảm từ $\mu_s F_N$ xuống $\mu_k F_N$. Vì vậy, theo @eq:nla-table, gia tốc nhảy ngay từ không lên \qty{0.7546}{m/s^2}. Cùng lúc đó, lực căng tụt xuống dưới trọng lượng của vật treo, từ \qty{5.886}{N} còn \qty{5.433}{N}. Vật treo trên \qty{0.40}{kg} nhưng không quá \qty{0.60}{kg} không làm khối bắt đầu trượt được. Nhưng sau khi đẩy nhẹ, khối cứ trượt tiếp và nhanh dần, vì $m_2 > \mu_k m_1$.

::: figure fig:nla-table-start {fig=s14-13-table-start width=1}
Khối của @ex:nla-table, với $\mu_s = 0{,}30$ và $\mu_k = 0{,}20$, theo khối lượng vật treo. (a) Gia tốc, đường cong nét đứt ứng với mặt bàn không ma sát. (b) Lực căng, đường nét đứt ứng với trọng lượng của vật treo. Hãy nhìn bước nhảy tại chỗ khối bắt đầu trượt.
:::

Trong hình động của @fig:nla-table-pulley, bạn đặt hai khối lượng và các hệ số ma sát. Bạn thấy khối có bắt đầu trượt hay không, và sau đó nó nhanh dần đến mức nào.

::: check chk:nla-table-pulley
1. Khối vật \qty{3.0}{kg} trên mặt bàn nhẵn nằm ngang được vật treo \qty{1.0}{kg} kéo. Tìm gia tốc và lực căng.
2. Ở @ex:nla-table, lực căng nhỏ hơn \qty{9.81}{N}. Vì sao?
3. Khối vật \qty{4.0}{kg} có $\mu_s = 0{,}25$ với mặt bàn. Những vật treo nào làm nó bắt đầu trượt?
4. Vật treo của @ex:nla-table bắt đầu chuyển động từ trạng thái đứng yên. Nó rơi được bao xa trong \qty{0.50}{s}?
5. Tăng gấp đôi cả hai khối lượng ở @ex:nla-table. Gia tốc và lực căng thay đổi thế nào?
:::

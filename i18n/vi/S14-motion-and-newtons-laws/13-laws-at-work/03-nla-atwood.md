---
title: Máy Atwood
source: content/S14-motion-and-newtons-laws/13-laws-at-work/03-nla-atwood.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Thả quả bóng từ độ cao một mét, và nó chạm sàn trong chưa tới nửa giây. Quá nhanh để đo bằng con lắc đếm giây. George Atwood gặp vấn đề này năm 1784. Ông viết rằng trên độ cao nhỏ, thời gian rơi tự do quá ngắn để quan sát cẩn thận. Quả bóng lăn xuống mặt dốc thì chậm hơn, nhưng sự lăn và cọ xát của nó làm hỏng phép thử [@atwood1784, pages 295 to 297]. Lời giải của ông là chiếc máy làm chậm sự rơi mà không đổi bản chất của nó. Mục này tìm gia tốc của máy và lực căng của dây bằng phương pháp của @sec:nla-method.

## Hai vật treo qua ròng rọc

**Máy Atwood** gồm hai vật treo ở hai đầu của một sợi dây vắt qua ròng rọc. Ở @fig:nla-atwood, hai vật là hai chai nước \qty{0.50}{kg} và \qty{0.60}{kg}. Chai nặng hơn đi xuống và kéo chai nhẹ hơn đi lên. Dây không giãn và luôn căng, nên trong cùng thời gian hai chai đi được cùng quãng đường, một lên một xuống. Chúng có cùng tốc độ ở mỗi thời điểm và gia tốc cùng độ lớn. Dây và ròng rọc nhẹ, ròng rọc trơn, nên lực căng như nhau ở hai đầu dây (@sec:spr-tension).

::: figure fig:nla-atwood {fig=s14-13-atwood width=1 interactive=nla-atwood}
Máy Atwood của @ex:nla-atwood-bottles. (a) Hai chai treo trên sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn; chai nặng hơn đi xuống nhanh dần. (b) Giản đồ lực của chai nhẹ hơn, với trục hướng lên. (c) Giản đồ lực của chai nặng hơn, với trục hướng xuống. Hãy so sánh lực kéo của dây với trọng lượng trong mỗi giản đồ.
:::

Trong hình động, bạn đặt hai khối lượng. Hai chai chuyển động, các mũi tên lực thay đổi, và các giá trị của $a$ và $F_T$ thay đổi theo.

Hãy theo phương pháp. *Các vật:* hai chai, vì mỗi chai có gia tốc riêng. *Các giản đồ lực:* mỗi chai chịu hai lực, lực kéo của dây $F_T$ hướng lên và trọng lượng của chai hướng xuống. *Các trục:* chai nhẹ hơn đi lên, nên trục của nó hướng lên; chai nặng hơn rơi xuống, nên trục của nó hướng xuống. Với các trục này, cả hai chai có cùng gia tốc dương $a$.

## Gia tốc và lực căng

::: derivation der:nla-atwood (Gia tốc và lực căng của máy Atwood)
Hai vật khối lượng $m_1$ và $m_2$ treo ở hai đầu sợi dây nhẹ không giãn. Vật $m_2$ nặng hơn, hoặc hai vật bằng nhau. Dây vắt qua ròng rọc nhẹ và trơn, và lực cản của không khí quá nhỏ, có thể bỏ qua. Khi đó lực căng $F_T$ như nhau ở hai đầu. Hai vật có gia tốc cùng độ lớn $a$, $m_1$ đi lên và $m_2$ đi xuống. Chọn trục của $m_1$ hướng lên và trục của $m_2$ hướng xuống. Theo @eq:snd-second-law cho mỗi vật,
$$ F_T - m_1 g = m_1 a , \qquad m_2 g - F_T = m_2 a . $$ {#eq:nla-atwood-pair}
Cộng hai phương trình. Lực căng bị khử, và $m_2 g - m_1 g = (m_1 + m_2)\,a$. Chia cho $m_1 + m_2$:
$$ a = \frac{(m_2 - m_1)\,g}{m_1 + m_2} . $$ {#eq:nla-atwood-a}
Phương trình thứ nhất cho $F_T = m_1 g + m_1 a$. Thay $a$ vào, và viết $m_1 g$ với cùng mẫu số:
$$ F_T = \frac{m_1 g\,(m_1 + m_2) + m_1 (m_2 - m_1)\,g}{m_1 + m_2} = \frac{2 m_1 m_2\, g}{m_1 + m_2} . $$ {#eq:nla-atwood-t}
:::

Hai kết quả cần mọi điều kiện của phép suy ra: dây nhẹ không giãn, ròng rọc nhẹ và trơn, và không có lực cản của không khí. Ròng rọc thật có khối lượng và có ma sát ở trục, và cả hai làm gia tốc nhỏ đi. Bài thực hành cuối chương đo khoảng chênh này với hai chai vắt qua cán chổi.

@eq:nla-atwood-a đọc giống định luật 2 Newton cho cả hệ. Hợp lực kéo hệ là hiệu của hai trọng lượng, $(m_2 - m_1)g$. Khối lượng mà lực này phải làm nhanh dần là toàn bộ khối lượng, $m_1 + m_2$, vì cả hai chai đều chuyển động. Atwood dùng chính hai cụm từ ấy: lực gây chuyển động và khối lượng được chuyển động [@atwood1784, pages 303 to 305].

Lực căng nằm giữa hai trọng lượng. Chai nhẹ hơn nhanh dần đi lên, nên dây kéo nó với lực lớn hơn trọng lượng của nó: $F_T = m_1 g + m_1 a$. Chai nặng hơn nhanh dần đi xuống, nên dây kéo nó với lực nhỏ hơn trọng lượng của nó: $F_T = m_2 g - m_2 a$. Sợi dây giữ được toàn bộ trọng lượng của chai nặng hơn sẽ làm chai đó không rơi được.

## Hai trường hợp giới hạn

Các công thức có qua được các phép thử của @sec:nla-method không? Hãy thử hai trường hợp giới hạn. Thứ nhất, cho hai khối lượng bằng nhau, $m_1 = m_2 = m$. Khi đó @eq:nla-atwood-a cho $a = 0$, và @eq:nla-atwood-t cho $F_T = 2m^2 g/(2m) = mg$. Hai chai cân bằng nhau, như hai khối lượng bằng nhau trên cân đĩa, và dây giữ đúng trọng lượng của mỗi chai. Cả hai kết quả đều đúng.

Thứ hai, cho $m_2$ lớn hơn $m_1$ rất nhiều, như chai đầy nước so với nắp chai. Khi đó $m_2 - m_1$ và $m_1 + m_2$ đều gần bằng $m_2$, nên $a$ gần bằng $g$: chai nặng rơi gần như tự do. Lực căng gần bằng $2 m_1 g$, gấp đôi trọng lượng của vật nhẹ. Lực kéo này cho vật nhẹ gia tốc gần bằng $g$ hướng lên, bằng gia tốc của vật nặng. Một lần nữa cả hai kết quả đều hợp lí.

@fig:nla-atwood-graph vẽ cả hai công thức giữa hai giới hạn này. Gia tốc chỉ phụ thuộc vào tỉ số $m_2/m_1$: hãy chia cả tử và mẫu của @eq:nla-atwood-a cho $m_1$. Gia tốc không bao giờ đạt tới $g$, vì $m_2 - m_1$ luôn nhỏ hơn $m_1 + m_2$. Câu trả lời $a > g$ cho máy Atwood là sai.

::: figure fig:nla-atwood-graph {fig=s14-13-atwood-graph width=1}
Hai kết quả của @der:nla-atwood theo tỉ số hai khối lượng. (a) Gia tốc tăng từ không khi hai khối lượng bằng nhau, về phía đường nét đứt $a = g$. (b) Lực căng khi $m_1 = \qty{0.50}{kg}$ tăng từ $m_1 g$ về phía đường nét đứt $2 m_1 g$. Chấm trên mỗi đồ thị là cặp chai của @ex:nla-atwood-bottles.
:::

## Hai chai

::: example ex:nla-atwood-bottles (Hai chai vắt qua ròng rọc)
Hai chai nước treo trên sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn, @fig:nla-atwood. Khối lượng của chúng là $m_1 = \qty{0.50}{kg}$ và $m_2 = \qty{0.60}{kg}$. Tìm gia tốc, lực căng của dây, và thời gian chai nặng hơn rơi \qty{1.0}{m} từ trạng thái đứng yên.

Dữ kiện: $m_1 = \qty{0.50}{kg}$, $m_2 = \qty{0.60}{kg}$, quãng rơi $\Delta x = \qty{1.0}{m}$, $g = \const{g}$. Dây nhẹ và không giãn, ròng rọc nhẹ và trơn, và lực cản của không khí quá nhỏ, có thể bỏ qua.

Ước lượng: hiệu hai khối lượng, \qty{0.1}{kg}, bằng khoảng một phần mười tổng khối lượng, \qty{1.1}{kg}. Vậy $a$ bằng khoảng một phần mười $g$, gần \qty{1}{m/s^2}. Lực căng nằm giữa hai trọng lượng, khoảng \qty{5}{N} và \qty{6}{N}.

Theo @eq:nla-atwood-a,
$$ a = \frac{(\qty{0.60}{kg} - \qty{0.50}{kg}) \times \const{g}}{\qty{1.10}{kg}} = \qty{0.8918}{m/s^2} \approx \qty{0.89}{m/s^2} . $$
Theo @eq:nla-atwood-t,
$$ F_T = \frac{2 \times \qty{0.50}{kg} \times \qty{0.60}{kg} \times \const{g}}{\qty{1.10}{kg}} = \qty{5.351}{N} \approx \qty{5.4}{N} . $$
Chai nặng hơn xuất phát từ trạng thái đứng yên, nên @eq:acc-x cho $\Delta x = \frac{1}{2} a t^2$, và
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{1.498}{s} \approx \qty{1.5}{s} . $$

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{m/s^2}$; $\mathrm{kg} \times \mathrm{kg} \times \mathrm{m/s^2} / \mathrm{kg} = \mathrm{kg\,m/s^2} = \mathrm{N}$; và thời gian ra đơn vị giây, như ở @ex:nla-bucket.

Kiểm tra: lực căng \qty{5.351}{N} nằm giữa hai trọng lượng $m_1 g = \qty{4.905}{N}$ và $m_2 g = \qty{5.886}{N}$. Mỗi chai tuân theo phương trình của nó: với chai nhẹ hơn, $\qty{5.351}{N} - \qty{4.905}{N} = \qty{0.446}{N}$, và $m_1 a = \qty{0.50}{kg} \times \qty{0.8918}{m/s^2} = \qty{0.446}{N}$. Hai khối lượng gần bằng nhau, gần trường hợp giới hạn thứ nhất, nên $a$ nhỏ. Rơi tự do \qty{1.0}{m} mất \qty{0.452}{s}, nên máy làm thời gian rơi dài hơn ba lần.
:::

## Chiếc máy của Atwood

Atwood chế tạo chiếc máy để kiểm tra các định luật chuyển động bằng thí nghiệm, @fig:nla-atwood-1784. Hai hộp giống nhau, A và B, treo trên sợi tơ mảnh vắt qua một bánh xe. Trục của bánh xe tựa trên bốn bánh xe nhỏ chống ma sát, nên nó quay gần như không có ma sát [@atwood1784, page 299]. Khi hai hộp đã cân bằng, ông đặt một quả cân nhỏ lên hộp A làm lực gây chuyển động. Ông cũng đo xem các bánh xe khó quay tới mức nào. Ông tính chúng như một khối lượng thêm vào khối lượng được chuyển động [@atwood1784, pages 301 and 302].

::: figure fig:nla-atwood-1784 {fig=s14-13-atwood-1784 width=0.9}
Chiếc máy của Atwood, vẽ lại bằng nét đơn giản theo bản khắc ở cuối sách của ông [@atwood1784]. Hộp A rơi xuống cạnh một thước cao, và hộp B đi lên. Bệ chặn hộp A lại, và vòng có thể nhấc một thanh nhỏ khỏi hộp A trên đường rơi. Con lắc treo ở trên đỉnh đếm từng giây.
:::

Trong một lần thử của ông, lực gây chuyển động là một quả cân nhỏ, và khối lượng được chuyển động bằng 64 quả cân như thế, nên $a = g/64$. Khi đó hộp A rơi 3 inch trong giây đầu tiên, 12 inch trong hai giây và 27 inch trong ba giây [@atwood1784, page 318]. Quãng đường tăng theo bình phương thời gian, như @eq:acc-x cho biết với vật rơi từ trạng thái đứng yên. Hãy kiểm tra bằng @eq:nla-atwood-a: $a = \const{g}/64 = \qty{0.1533}{m/s^2}$, và trong một giây hộp A rơi $\frac{1}{2} a t^2 = \qty{0.0766}{m}$, tức là 3,02 inch.

Làm sao đo thời gian rơi vài giây khi không có đồng hồ bấm giây? Atwood đo thời gian mỗi lần rơi bằng tai. Cái bệ trên thước chặn hộp A ở một vạch đã chọn. Ông lắng nghe để tiếng hộp chạm bệ và tiếng nhịp con lắc vang lên cùng lúc [@atwood1784, pages 307 and 308]. Ông cũng có thể bỏ lực gây chuyển động ra giữa đường rơi. Khi đó quả cân trên hộp A là một thanh dẹt, và cái vòng trên thước nhấc nó ra khi hộp A đi qua. Không còn hợp lực, hộp A tiếp tục chuyển động với tốc độ đều, như định luật 1 Newton nói. Quãng đường trong vài giây tiếp theo cho biết tốc độ mà hộp đã đạt được [@atwood1784, pages 309 to 311].

::: check chk:nla-atwood
1. Vì sao hai chai của máy Atwood có gia tốc cùng độ lớn?
2. Vì sao lực căng như nhau ở hai đầu dây?
3. $a$ và $F_T$ bằng bao nhiêu khi hai khối lượng bằng nhau?
4. Máy Atwood có thể cho gia tốc lớn hơn $g$ không? Nêu lí do.
5. Ở @ex:nla-atwood-bottles, vì sao lực căng nhỏ hơn trọng lượng của chai nặng hơn?
:::

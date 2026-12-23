---
title: "Thực hành: hai chai treo qua hai ròng rọc"
source: content/S14-motion-and-newtons-laws/13-laws-at-work/07-nla-atwood-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Máy Atwood ở @sec:nla-atwood dự đoán gia tốc của hai vật treo từ hai khối lượng và $g$. Trong bài thực hành này, bạn kiểm tra dự đoán đó bằng hai chai nước, một sợi dây và một cán chổi. Dự đoán ở @der:nla-atwood đúng với dây nhẹ vắt qua ròng rọc nhẹ quay không ma sát. Ròng rọc thật luôn có ít nhiều ma sát, và ma sát làm hai chai nhanh dần chậm hơn so với dự đoán.

Coi lực ma sát ở các ròng rọc là một lực $F_f$ duy nhất, ngược chiều chuyển động của dây. Khi đó lực căng thay đổi một lượng $F_f$ khi dây đi qua các ròng rọc. Dây kéo chai nặng 2 bằng lực $F_{T2}$, và kéo chai nhẹ 1 bằng lực nhỏ hơn $F_{T1}$. Định luật 2 cho từng chai, cùng với lực ma sát, cho ba phương trình:
$$ m_2 g - F_{T2} = m_2 a , \qquad F_{T1} - m_1 g = m_1 a , \qquad F_{T2} - F_{T1} = F_f . $$
Cộng ba phương trình lại thì các lực căng mất đi, và ta được
$$ a = \frac{(m_2 - m_1)\,g - F_f}{m_1 + m_2} . $$ {#eq:nla-lab-friction}
Với $F_f = 0$, đây là dự đoán $a_0$ ở @sec:nla-atwood. Bây giờ cho năm cặp chai cùng một tổng khối lượng $M = m_1 + m_2$. Khi đó gia tốc của mỗi cặp thấp hơn dự đoán cùng một lượng, $a_0 - a = F_f / M$. Vậy độ chênh giữa gia tốc dự đoán và gia tốc đo được cho ta lực ma sát.

## Bài thực hành

::: lab lab:nla-atwood-bottles (Hai chai treo qua hai ròng rọc) {kind=home kit=phone}
*Mục tiêu.* Đo gia tốc của hai chai nước nối với nhau bằng một sợi dây vắt qua cán chổi, với năm cặp khối lượng. So sánh mỗi kết quả với dự đoán ở @sec:nla-atwood, và tìm lực ma sát ở các ròng rọc từ các độ chênh.

*Dụng cụ.* Hai chai nhựa \qty{1.5}{L} có nắp vặn kín, và nước. Khoảng \qty{3}{m} dây nhẹ và bền, chẳng hạn dây câu cá bện chịu tải từ \qty{10}{kg} trở lên. Hai ròng rọc phơi quần áo nhỏ có móc, và một cán chổi. Hai giá đỡ chắc chắn cao bằng nhau, chẳng hạn hai tủ sách cao hoặc hai thang gấp. Cân nhà bếp đọc tới \qty{1}{g}, thước mét, băng dính và một tấm đệm dày. Điện thoại quay được 60 khung hình mỗi giây, một chồng sách để đặt điện thoại, và máy tính có Tracker (@sec:vel-tracker-lab).

*Lắp đặt.* @fig:nla-lab-setup vẽ cách lắp đặt. Một người lớn đặt cán chổi nằm ngang trên đỉnh hai giá đỡ, cao hơn sàn khoảng \qty{1.8}{m}. Dán chặt hai đầu cán chổi bằng băng dính để nó không lăn được. Treo hai ròng rọc vào cán chổi, cách nhau \qty{30}{cm}. Khi đó hai chai đi ngang qua nhau ở khoảng cách \qty{30}{cm}, nên không thể chạm nhau. Buộc một đầu dây vào nắp chai 1. Luồn dây lên qua ròng rọc thứ nhất, sang ròng rọc thứ hai, rồi xuống nắp chai 2. Chọn chiều dài dây sao cho chai 2 treo cao hơn tấm đệm \qty{80}{cm} khi chai 1 đứng trên tấm đệm. Dán thước mét thẳng đứng vào giá đỡ cạnh chai 2, trong mặt phẳng của hai chai. Đầu trên của thước ngang với nắp chai 2. Đặt điện thoại trước hai chai khoảng \qty{2}{m}, ngang với giữa quãng rơi. Cả quãng rơi và thước mét phải lấp đầy khung hình.

::: figure fig:nla-lab-setup {fig=s14-13-lab-setup width=0.9}
Cách lắp đặt bài thực hành, nhìn từ phía trước (không theo tỉ lệ). Điện thoại đặt trước hai chai khoảng \qty{2}{m}, và được vẽ ở bên cạnh. Dây đi từ chai nhẹ trên tấm đệm, qua hai ròng rọc trên cán chổi, rồi xuống chai nặng. Hãy tìm thước mét cạnh đường đi của chai nặng.
:::

Dây cũng có thể vắt thẳng qua cán chổi, không cần ròng rọc. Nhưng khi đó dây bám vào gỗ, và lực bám tăng theo lực căng. Các cặp nhẹ thường không chuyển động chút nào, nên hãy dùng ròng rọc nếu có thể.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn về $a$ cho mỗi cặp khối lượng, theo công thức ở @sec:nla-atwood.
2. Đổ nước vào cả hai chai tới \qty{1.000}{kg} trên cân nhà bếp, cân cả nắp.
3. Tìm lực ma sát trước. Thêm \qty{5}{g} nước vào chai 2, rồi đẩy nhẹ nó xuống. Quan sát xem nó chậm dần, giữ tốc độ đều hay nhanh dần.
4. Mỗi lần thêm \qty{5}{g} nữa, tới khi chai 2 giữ tốc độ đều sau cú đẩy. Ghi lại khối lượng thêm này, $\Delta m_0$.
5. Đổ nước vào hai chai cho cặp thứ nhất, \qty{0.950}{kg} và \qty{1.050}{kg}. Các cặp khác là \qty{0.900}{kg} và \qty{1.100}{kg}, cứ thế tới \qty{0.750}{kg} và \qty{1.250}{kg}.
6. Giữ chai 1 trên tấm đệm, bắt đầu quay rồi buông tay. Dừng quay khi chai 2 chạm tấm đệm.
7. Quay ba lần chạy cho mỗi cặp trong năm cặp.
8. Trong Tracker, đặt tỉ lệ theo thước mét và cho trục $y$ hướng xuống. Đánh dấu nắp chai 2 cứ ba khung hình một lần, tới khi nó đã rơi \qty{75}{cm}.
9. Khớp đường cong $y = A t^2 + B t + C$ với các điểm bằng công cụ dữ liệu của Tracker. Theo @eq:acc-x, gia tốc là $a = 2A$.
10. Tìm trung bình và nửa khoảng biến thiên của ba lần chạy ở mỗi cặp. Dùng nửa khoảng biến thiên lớn nhất làm độ bất định của mọi giá trị trung bình, như ở @sec:acc-ramp-lab.
11. Vẽ $a$ đo được theo $a$ dự đoán, với thanh sai số, và kẻ đường mà trên đó hai giá trị bằng nhau.

::: safety
Chỉ dùng chai từ \qty{1.5}{L} trở xuống, và vặn chặt từng nắp trước mỗi lần chạy. Một người lớn đứng trên sàn để lắp giá đỡ và cán chổi, rồi kiểm tra xem băng dính có giữ chắc không. Chọn giá đỡ vững, không thể bị lật đổ. Trong lúc chạy, không ai được giữ cán chổi. Đặt tấm đệm dưới chai đang rơi, và không để chân hay tay ở dưới chai. Trước mỗi lần chạy, kiểm tra xem dây và các nút buộc có bị mòn không. Thay dây nếu có sợi bị sờn. Khi chai nặng đã chạm đệm, chai nhẹ còn đi lên thêm một chút rồi rơi trở xuống. Giữ mặt tránh xa đường đi của chai nhẹ, và bắt lấy nó từ bên cạnh.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng. Máy tính tạo ra chúng để cho thấy bài thực hành cho kết quả ra sao, và số đọc của chính bạn sẽ khác. Máy lấy lực ma sát \qty{0.20}{N} ở hai ròng rọc, và cho nó thay đổi khoảng 10 phần trăm từ lần chạy này sang lần chạy khác. Máy buông hai chai ở một thời điểm ngẫu nhiên giữa hai khung hình. Mỗi vị trí từ Tracker có độ phân tán \qty{2}{mm} do các cú bấm, và được làm tròn tới milimét.

Lần đo ma sát làm trước. Với \qty{15}{g} nước thêm, chai 2 chậm dần gần tới đứng yên trên quãng \qty{75}{cm} sau cú đẩy. Với \qty{20}{g}, nó giữ tốc độ đều, còn với \qty{25}{g}, tốc độ của nó tăng khoảng một phần ba. Vậy $\Delta m_0 = \qty{20}{g} \pm \qty{5}{g}$. Khi tốc độ đều, trọng lượng của phần nước thêm cân bằng với lực ma sát, và $F_f = \Delta m_0\, g = \qty{0.20}{N} \pm \qty{0.05}{N}$. Khi không đẩy, hai chai đứng yên cả với \qty{15}{g} lẫn với \qty{20}{g}.

Ở năm cặp, chai 2 rơi hết \qty{75}{cm} trong \qty{0.8}{s} tới \qty{2.0}{s}. Lấy một điểm sau mỗi \qty{0.05}{s}, ta có 16 tới 40 điểm cho mỗi phép khớp. @fig:nla-lab-track cho thấy lần chạy đầu của cặp nhẹ nhất và của cặp nặng nhất. Phép khớp của cặp nặng nhất cho $A = \qty{1.168}{m/s^2}$, nên $a = 2A = \qty{2.34}{m/s^2}$. Các điểm nằm trên đường cong khớp, lệch không quá vài milimét. $B$ và $C$ cho tốc độ và vị trí ở khung hình đầu tiên. Chúng phụ thuộc vào thời điểm buông tay, còn $a$ thì không.

::: figure fig:nla-lab-track {fig=s14-13-lab-track width=0.9}
Vị trí $y$ của nắp chai 2 theo thời gian $t$, ở lần chạy đầu của cặp nhẹ nhất và cặp nặng nhất (số đọc mô phỏng). Mỗi đường cong là đường khớp $y = A t^2 + B t + C$ với các điểm của nó. Hãy xem cặp nặng đi hết \qty{75}{cm} sớm hơn bao nhiêu.
:::

Bảng cho dự đoán $a_0$ với ròng rọc nhẹ và trơn, ba lần chạy của mỗi cặp, trung bình và nửa khoảng biến thiên của chúng. Hàng cuối là độ chênh $a_0 - a$ giữa dự đoán và giá trị trung bình.

| $m_1$ (kg) | 0,950 | 0,900 | 0,850 | 0,800 | 0,750 |
| --- | --- | --- | --- | --- | --- |
| $m_2$ (kg) | 1,050 | 1,100 | 1,150 | 1,200 | 1,250 |
| $a_0$ dự đoán (m/s²) | 0,4905 | 0,9810 | 1,4715 | 1,9620 | 2,4525 |
| lần chạy 1 (m/s²) | 0,40 | 0,86 | 1,36 | 1,84 | 2,34 |
| lần chạy 2 (m/s²) | 0,40 | 0,89 | 1,37 | 1,86 | 2,36 |
| lần chạy 3 (m/s²) | 0,38 | 0,87 | 1,36 | 1,85 | 2,38 |
| $a$ trung bình (m/s²) | 0,393 | 0,873 | 1,363 | 1,850 | 2,360 |
| nửa khoảng biến thiên (m/s²) | 0,010 | 0,015 | 0,005 | 0,010 | 0,020 |
| độ chênh $a_0 - a$ (m/s²) | 0,0975 | 0,1080 | 0,1085 | 0,1120 | 0,0925 |

Nửa khoảng biến thiên lớn nhất là \qty{0.020}{m/s^2}, nên mỗi giá trị trung bình $a$ có độ bất định $\delta a = \qty{0.020}{m/s^2}$. Cân đọc mỗi chai tới \qty{1}{g}, nên hiệu hai khối lượng chắc chắn tới \qty{2}{g}. Khi đó mỗi dự đoán $a_0$ chắc chắn tới $\qty{2}{g} \times \const{g} / \qty{2.000}{kg}$, tức \qty{0.0098}{m/s^2}.

@fig:nla-lab-gap vẽ năm giá trị trung bình theo dự đoán của chúng. Cả năm điểm đều nằm dưới đường nét đứt, là đường mà trên đó hai giá trị bằng nhau. Năm độ chênh có bằng nhau không, như @eq:nla-lab-friction nói? Chúng nằm giữa \qty{0.0925}{m/s^2} và \qty{0.1120}{m/s^2}, không có xu hướng nào từ các cặp nhẹ tới các cặp nặng. Độ phân tán của chúng nhỏ hơn độ bất định của các giá trị trung bình. Vì vậy các điểm nằm trên một đường thẳng song song với đường nét đứt.

::: figure fig:nla-lab-gap {fig=s14-13-lab-gap width=0.9}
(a) Gia tốc đo được của mỗi cặp theo dự đoán của nó với ròng rọc nhẹ và trơn (số đọc mô phỏng). Đường nét đứt đánh dấu các giá trị bằng nhau, và đường liền nằm dưới nó một khoảng bằng độ chênh trung bình. (b) Độ chênh của mỗi cặp, phóng to, với thanh sai số $\delta a$. Hãy kiểm tra xem mọi thanh sai số có chạm đường liền và không chạm đường nét đứt không.
:::

::: example ex:nla-lab-friction (Lực ma sát từ các độ chênh)
Năm độ chênh trong bảng là \qty{0.0975}{m/s^2}, \qty{0.1080}{m/s^2}, \qty{0.1085}{m/s^2}, \qty{0.1120}{m/s^2} và \qty{0.0925}{m/s^2}. Cả năm cặp đều có tổng khối lượng \qty{2.000}{kg}. Hãy tìm lực ma sát ở các ròng rọc, kèm độ bất định.

Dữ kiện: độ chênh trung bình $\Delta a = \qty{0.1037}{m/s^2}$ và tổng khối lượng $M = \qty{2.000}{kg}$. Nửa khoảng biến thiên của các độ chênh là \qty{0.00975}{m/s^2}.

Ước lượng: độ chênh vào khoảng \qty{0.1}{m/s^2}, và $M$ là \qty{2}{kg}. Vậy lực ma sát vào khoảng \qty{0.2}{N}, bằng trọng lượng của \qty{20}{g} nước.

Theo @eq:nla-lab-friction, độ chênh là $F_f / M$, nên
$$ F_f = M\,\Delta a = \qty{2.000}{kg} \times \qty{0.1037}{m/s^2} = \qty{0.2074}{N} . $$

Độ bất định của nó bằng $M$ nhân nửa khoảng biến thiên của các độ chênh, $\qty{2.000}{kg} \times \qty{0.00975}{m/s^2} = \qty{0.0195}{N}$. Vậy
$$ F_f = \qty{0.21}{N} \pm \qty{0.02}{N} . $$

Đơn vị: $\mathrm{kg} \times \mathrm{m/s^2}$ là niutơn.

Kiểm tra: kết quả phù hợp với lần đo ma sát, $\qty{0.20}{N} \pm \qty{0.05}{N}$, và gần với ước lượng.
:::

Bây giờ hãy kiểm tra dự đoán với một cặp, \qty{0.800}{kg} và \qty{1.200}{kg}. Hai giá trị phù hợp với nhau khi hiệu của chúng nhỏ hơn tổng hai độ bất định. Gia tốc đo được là $a = \qty{1.85}{m/s^2} \pm \qty{0.02}{m/s^2}$. Ròng rọc nhẹ và trơn dự đoán $a_0 = \qty{1.9620}{m/s^2} \pm \qty{0.0098}{m/s^2}$. Hai giá trị chênh nhau \qty{0.112}{m/s^2}, lớn hơn nhiều so với tổng hai độ bất định, \qty{0.030}{m/s^2}. Vậy dự đoán không có ma sát không đạt.

Dự đoán có ma sát lấy $F_f$ từ lần đo ma sát, không lấy từ các độ chênh. Nhờ vậy phép kiểm tra công bằng, vì các lần chạy của chính cặp này không tham gia vào nó. Với $F_f = \qty{0.196}{N}$, bằng trọng lượng của \qty{20}{g}, @eq:nla-lab-friction dự đoán \qty{1.864}{m/s^2}. Độ bất định \qty{5}{g} của $\Delta m_0$ cộng thêm $\qty{5}{g} \times \const{g} / \qty{2.000}{kg} = \qty{0.0245}{m/s^2}$ vào \qty{0.0098}{m/s^2} của $a_0$. Vậy dự đoán là $\qty{1.864}{m/s^2} \pm \qty{0.034}{m/s^2}$, tức $\qty{1.86}{m/s^2} \pm \qty{0.03}{m/s^2}$. Nó chênh với giá trị đo được \qty{1.850}{m/s^2} một lượng \qty{0.014}{m/s^2}, nhỏ hơn tổng hai độ bất định, \qty{0.054}{m/s^2}. Vậy dự đoán có ma sát đạt. Bốn cặp còn lại cũng đạt phép kiểm tra này, còn khi không tính ma sát thì cả năm cặp đều không đạt.

## Bài thực hành cho thấy điều gì

Hai chai chuyển động đúng như định luật 2 dự đoán, khi mô hình tính đến lực ma sát ở các ròng rọc. Ròng rọc nhẹ và trơn dự đoán quá lớn ở mọi cặp. So với kết quả đo, độ chênh là 4 phần trăm ở cặp nặng nhất và 25 phần trăm ở cặp nhẹ nhất. Độ chênh như nhau ở cả năm cặp, đúng như @eq:nla-lab-friction nói với cùng một tổng khối lượng. Lực ma sát tìm từ các độ chênh, $\qty{0.21}{N} \pm \qty{0.02}{N}$, phù hợp với lần đo ma sát và với \qty{0.20}{N} của mô phỏng.

Tổng khối lượng như nhau còn giúp theo một cách thứ hai. Lực căng ở cả năm cặp nằm giữa \qty{9.1}{N} và \qty{9.9}{N}, nên các ròng rọc chịu tải gần như nhau. Lực ma sát ở trục quay tăng theo tải trên trục, nên lực ma sát gần như không đổi từ cặp này sang cặp khác.

Có bốn hiệu ứng làm kết quả lệch theo cùng một chiều. Chúng là sai số hệ thống, và chạy thêm nhiều lần cũng không loại bỏ được.

- Bánh xe cần một lực để quay nhanh hơn, cũng như vật cần một lực để nhanh dần. Hai bánh xe nhựa nhỏ có tác dụng như khoảng \qty{15}{g} khối lượng thêm, và chúng làm mọi $a$ giảm chưa tới 1 phần trăm. Độ chênh này tăng theo $a$, nên nó hiện ra thành độ dốc ở @fig:nla-lab-gap, không phải thành một độ dịch.
- Không khí cản chai đang rơi. Ở \qty{1.9}{m/s}, tốc độ lớn nhất trong bài thực hành, lực cản lên chai \qty{1.5}{L} vào khoảng \qty{0.014}{N}. Lực này nhỏ hơn một phần mười lực ma sát.
- Thước mét đặt gần điện thoại hơn hai chai trông dài hơn trong hình. Khi đó Tracker cho mọi khoảng cách quá nhỏ, và mọi $a$ quá nhỏ. Hãy giữ thước trong mặt phẳng của hai chai.
- Dây bị giãn làm hai chai nảy lên nảy xuống lúc bắt đầu. Khi đó các điểm đầu tiên lệch khỏi đường cong. Dây bện giãn ít hơn dây ni lông một sợi.

::: check chk:nla-atwood-lab
1. Vì sao cả năm cặp trong bài thực hành có cùng tổng khối lượng?
2. Phép khớp của một lần chạy cho $A = \qty{0.20}{m/s^2}$. Gia tốc bằng bao nhiêu?
3. Ở lần đo ma sát, chai 2 giữ tốc độ đều với \qty{20}{g} nước thêm. Vì sao khối lượng thêm này cho ta lực ma sát?
4. Một người bạn dán thước mét gần điện thoại hơn hai chai \qty{30}{cm}. Gia tốc của bạn ấy ra quá lớn hay quá nhỏ?
5. Độ chênh vào khoảng \qty{0.10}{m/s^2} ở mọi cặp. Vì sao nó chiếm phần lớn hơn trong $a$ ở cặp nhẹ nhất so với ở cặp nặng nhất?
:::

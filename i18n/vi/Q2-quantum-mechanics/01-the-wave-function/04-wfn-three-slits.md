---
title: Có đúng là bình phương không?
source: content/Q2-quantum-mechanics/01-the-wave-function/04-wfn-three-slits.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mọi điều cho tới đây đều dựa trên quy tắc Born: cộng các biên độ, rồi bình phương. Làm sao ta biết đó là bình phương mà không phải luỹ thừa 2,01? Khi quy tắc được tìm ra, không ai suy ra nó từ một điều đơn giản hơn. Mục này biến câu hỏi ấy thành một phép đo không cần đến lí thuyết nào về các khe.

## Một dòng chú thích

Mùa hè năm 1926, Max Born tính xem electron tán xạ trên một nguyên tử như thế nào. Phương trình Schrödinger cho ông một sóng ở phía sau nguyên tử, và ông phải nói sóng ấy có nghĩa gì. Ông viết rằng biên độ của sóng cho xác suất của mỗi hướng. Trước khi bài báo được in, ông thêm một chú thích ở cuối trang: xét kĩ hơn thì xác suất tỉ lệ với bình phương của biên độ [@born1926]. Quy tắc nâng đỡ toàn bộ cơ học lượng tử đã bước vào ngành này dưới dạng một chỗ sửa trên bản in thử.

Từ đó đến nay, quy tắc này đã qua được mọi phép kiểm tra, vì mỗi tiên đoán thành công đều dùng nó. Nhưng một phép kiểm tra như vậy kiểm tra nhiều thứ cùng lúc: quy tắc, phương trình và hình dạng của dụng cụ. Một phép kiểm tra sắc bén hơn phải nhắm vào riêng phép bình phương.

## Ba đường, nhưng chỉ có từng cặp

Mở ba khe $A$, $B$ và $C$. Các biên độ cộng với nhau, và bình phương của tổng ba số có cùng loại số hạng như trước:
$$ |\Psi_A + \Psi_B + \Psi_C|^2 = |\Psi_A|^2 + |\Psi_B|^2 + |\Psi_C|^2 + I_{AB} + I_{BC} + I_{AC} . $$ {#eq:wfn-three}
Ở đây $I_{AB} = \Psi_A^*\Psi_B + \Psi_A\Psi_B^*$ là số hạng thứ ba của @eq:wfn-cross-term cho cặp $A$ và $B$, và hai số hạng kia cũng vậy cho cặp của chúng. Hãy tìm một số hạng chứa cả ba biên độ. Không có số hạng nào như thế. Bình phương là tích của hai thừa số, nên mỗi số hạng chỉ nối được nhiều nhất hai đường.

Mọi số hạng ở vế phải đều đo được khi mở một hoặc hai khe. Gọi $P_{AB}$ là số đếm khi $A$ và $B$ mở. Theo @eq:wfn-cross-term, $I_{AB} = P_{AB} - P_A - P_B$. Đưa cả ba cặp vào @eq:wfn-three. Khi đó mỗi số đếm của một khe xuất hiện một lần với dấu cộng và hai lần với dấu trừ. Vậy
$$ P_{ABC} = P_{AB} + P_{BC} + P_{AC} - P_A - P_B - P_C . $$ {#eq:wfn-three-sum}
Hình ảnh của ba khe không cho biết điều gì mới. Ai đã đo từng khe và từng cặp khe thì tính được nó. Đó là câu trả lời cho dự đoán thứ tư, và cũng là chỗ mà một phép kiểm tra có thể nhắm vào. Gọi hiệu của hai vế là
$$ \varepsilon = P_{ABC} - P_{AB} - P_{BC} - P_{AC} + P_A + P_B + P_C . $$ {#eq:wfn-epsilon}
Quy tắc Born nói rằng $\varepsilon = 0$, ở mọi chỗ trên màn, với mọi bề rộng khe và mọi bước sóng. Bạn không cần biết giá trị nào trong số đó.

@fig:wfn-shutters kiểm tra điều này ở giữa màn, nơi mọi mũi tên cùng hướng. Một khe cho số đếm 1, một cặp cho 4 và cả ba khe cho 9. Vậy $\varepsilon = 9 - 3 \times 4 + 3 \times 1 = 0$.

::: figure fig:wfn-shutters {fig=q2-01-shutters width=1}
Tám cách mở ba khe, cùng với số đếm mà quy tắc Born cho ở giữa màn trong mỗi trường hợp. Một khe cho 1, hai khe cho $2^2 = 4$, ba khe cho $3^2 = 9$. Dấu cho biết số đếm đó vào $\varepsilon$ như thế nào. Tổng là $9 - 12 + 3 = 0$.
:::

Bây giờ giả sử thiên nhiên dùng một luỹ thừa $s$ hơi khác 2. Ở giữa màn, một cặp khe sẽ cho $2^s$ và ba khe cho $3^s$. Tổng không còn triệt tiêu nữa: $\varepsilon = 3^s - 3 \times 2^s + 3$. Để có một thang so sánh, ta chia cho tổng $\delta_2$ của ba số hạng cặp $|I_{AB}| + |I_{BC}| + |I_{AC}|$. Tỉ số này được kí hiệu là
$$ \kappa = \frac{\varepsilon}{\delta_2} . $$ {#eq:wfn-kappa}
Ở giữa màn, $\delta_2 = 3(2^s - 2)$, bằng 6 với phép bình phương. Với $s = 2{,}02$, bạn được $\varepsilon = 0{,}032$ và $\kappa = 0{,}005$. Vậy khi $s$ gần 2, tỉ số này bằng khoảng một phần tư của $s - 2$. Phép đo $\kappa$ chính xác đến một phần trăm cho biết luỹ thừa chính xác đến khoảng 0,04.

## Phép đo

Năm 2010, Urbasi Sinha, Christophe Couteau, Thomas Jennewein, Raymond Laflamme và Gregor Weihs làm phép đo này với ánh sáng [@sinha2010]. Quy tắc Born đúng với photon cũng như với electron. Họ cắt ba khe trên một lá thép. Trước lá thép có một tấm chắn thứ hai trượt được, với các lỗ rộng hơn, để hở một khe, hai khe, ba khe hoặc không khe nào. Máy dò đứng yên ở chỗ sáng chính giữa.

Họ đo cả tám trường hợp của @fig:wfn-shutters. Trường hợp mọi khe đều đóng cho số đếm $P_0$ mà máy dò chỉ trong bóng tối. Số đếm này nằm trong cả bảy số đếm kia, và phải được loại đi. Trong @eq:wfn-epsilon, ba số đếm mang dấu trừ và bốn số đếm mang dấu cộng, nên còn thừa một $P_0$, và bạn trừ nó đi một lần.

Trong mỗi vòng đo, thứ tự của tám trường hợp được chọn ngẫu nhiên. Nếu đèn sáng dần lên, một thứ tự cố định sẽ luôn làm lợi cho những trường hợp đo sau cùng. Với thứ tự ngẫu nhiên, sự trôi ấy rơi vào mọi trường hợp đều như nhau, và lấy trung bình thì nó mất đi. @tbl:wfn-kappa cho các kết quả, và @fig:wfn-kappa vẽ chúng.

| Nguồn | Máy dò | $\kappa$ | Khoảng cách tới 0 |
|---|---|---|---|
| Laser | máy đo công suất | $0{,}0073 \pm 0{,}0018$ | 4,1 độ lệch chuẩn |
| Laser yếu | máy đếm photon | $0{,}0034 \pm 0{,}0038$ | 0,9 |
| Từng photon một | máy đếm photon | $0{,}0064 \pm 0{,}0119$ | 0,5 |

: Ba kết quả năm 2010, ở chỗ sáng chính giữa [@sinha2010]. {#tbl:wfn-kappa}

::: figure fig:wfn-kappa {fig=q2-01-kappa width=0.8}
Ba giá trị $\kappa$ đo được năm 2010 [@sinha2010], kèm độ lệch chuẩn của chúng. Dải màu xám là $|\kappa| < 0{,}01$, giới hạn mà các tác giả đưa ra sau khi tính đến các sai số của dụng cụ.
:::

## Cách không bốn độ lệch chuẩn

Hãy nhìn hàng đầu tiên của @tbl:wfn-kappa. Kết quả cách không một khoảng bằng bốn lần độ lệch chuẩn của nó. Theo các quy tắc về số đếm, điều này hầu như không bao giờ xảy ra do ngẫu nhiên. Phải chăng laser đã phá vỡ quy tắc Born?

Độ lệch chuẩn chỉ cho biết những gì thay đổi từ vòng đo này sang vòng đo khác. Một sai số giống nhau ở mọi vòng đo thì vẫn ẩn trong đó. Các tác giả đã tìm những sai số như vậy, và thấy có hai sai số đủ lớn.

Thứ nhất là máy đo công suất. Khi ánh sáng mạnh gấp đôi, máy phải chỉ gấp đôi, nhưng nó chỉ đúng đến $\qty{0.5}{\%}$. Phép kiểm tra so sánh 9 với $3 \times 4 - 3$. Một máy đo hơi lệch ở phía ánh sáng mạnh làm số 9 thay đổi nhiều hơn số 4 và số 1. Khi đó $\varepsilon$ không còn bằng không, và nó có thể mang dấu này hoặc dấu kia. Các tác giả thấy rằng điều này có thể gây ra $|\kappa| = 0{,}003$.

Thứ hai là tấm chắn trượt. Trong trường hợp $BC$, lỗ dành cho khe $B$ đã bị cắt lệch $\qty{8}{\micro m}$. Vì thế, ánh sáng qua khe thay đổi tới 3 phần trăm, và điều này có thể gây ra $|\kappa| = 0{,}01$.

Vậy hàng đầu tiên không cho biết điều gì mới về thiên nhiên. Nó cho biết dụng cụ này tốt đến đâu. Các tác giả kết luận rằng nếu có số hạng nào nối cả ba đường thì nó nhỏ hơn một phần trăm của các số hạng cặp. Nói theo luỹ thừa, $s$ bằng 2 với sai lệch không quá khoảng 0,04. Khi đọc một kết quả, trước hết hãy hỏi nó cách giá trị trông đợi bao nhiêu độ lệch chuẩn. Sau đó hãy hỏi độ lệch chuẩn đã bỏ sót điều gì.

::: remark rem:wfn-openings (Biên độ của các khe có cộng với nhau chính xác không?)
Quy tắc "cộng trước, bình phương sau" có hai phần, và phép kiểm tra cần cả hai. Ta đã lấy $\Psi_1$ từ một lần đo với khe 2 đóng. Nhưng một khe đóng là một mẩu vách, còn một khe mở là một cái lỗ. Sóng ở mép khe 1 cảm nhận được đôi chút khác biệt này. Vì vậy sóng của hai khe cùng mở không đúng bằng tổng của hai sóng riêng lẻ. Phương trình Schrödinger vẫn tuyến tính, và quy tắc Born vẫn đúng. Cái hơi sai là cách chọn $\Psi_1$ và $\Psi_2$.

Năm 2015, Aninda Sinha, Aravind Vijay và Urbasi Sinha tính độ lớn của hiệu ứng này [@sinha2015]. Với các khe rộng $\qty{30}{\micro m}$ trong ánh sáng $\qty{810}{nm}$, họ được $|\kappa|$ khoảng $6 \times 10^{-7}$. (Họ chia $\varepsilon$ cho số đếm ở giữa màn chứ không chia cho $\delta_2$, và điều này làm con số thay đổi chưa tới 2 lần.) Giá trị ấy nhỏ hơn các sai số năm 2010 khoảng mười nghìn lần. Trong tập này ta bỏ qua nó.
:::

::: check chk:wfn-three-slits
1. Bốn khe đang mở. Bình phương của tổng có bao nhiêu số hạng cặp? Có số hạng nào nối ba đường không?
2. Tại một chỗ tối của cặp $A$ và $B$, một người bạn đo được $P_A = P_B = P_C = 1$, $P_{AB} = 0$ và $P_{BC} = P_{AC} = 2$. Quy tắc Born cho $P_{ABC}$ bằng bao nhiêu?
3. Vì sao các tác giả đo cả trường hợp ba khe đều đóng?
:::

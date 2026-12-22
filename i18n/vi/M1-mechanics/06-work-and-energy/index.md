---
title: Công và năng lượng
source: content/M1-mechanics/06-work-and-energy/index.md
source_hash: "2f71f4af"
translator: agent:m1ch06
reviewed_by: ""
---

::: figure fig:coaster-opening {fig=m1-06-opening-coaster-v-vs-h width=1}
Tốc độ lớn nhất của các tàu lượn siêu tốc lớn theo độ cao của đoạn đổ dốc đầu tiên. Mỗi điểm là một tàu lượn có xích kéo hoặc cáp kéo [@rcdb2026]. Bình phương tốc độ tăng tỉ lệ với độ cao, và các điểm nằm gần đường thẳng $v^2 = 2gh$, hơi thấp hơn đường này một chút. Các thanh sai số, do việc làm tròn các giá trị đã công bố, nhỏ hơn các điểm. Chương này rút ra đường thẳng đó và giải thích khoảng hụt.
:::

Một sợi xích kéo toa tàu lượn siêu tốc lên đỉnh ngọn đồi đầu tiên. Sau đó xích nhả ra, và không còn động cơ nào đẩy toa nữa. Toa lao xuống, leo lên, lộn ngược qua một vòng nhào lộn, chạy qua các ngọn đồi tiếp theo, rồi trở về ga mà vẫn còn chạy nhanh. Hãy nhìn các ngọn đồi: không ngọn nào phía sau cao hơn ngọn đầu tiên. Khi toa leo dốc, tốc độ của nó được cất giữ ở đâu?

@fig:coaster-opening gợi ý câu trả lời. Với mỗi tàu lượn siêu tốc lớn, hình cho biết độ cao $h$ của đoạn đổ dốc đầu tiên và tốc độ lớn nhất $v$ ở chân đoạn dốc đó. Các tàu lượn này do nhiều hãng ở nhiều nước chế tạo, và các toa có khối lượng rất khác nhau. Thế nhưng các điểm lại nằm gần một đường thẳng, $v^2 = 2gh$, và khối lượng của toa không có mặt trong đó. Các điểm nằm hơi thấp hơn đường thẳng, không bao giờ cao hơn.

Chương này giải thích đường thẳng đó bằng một đại lượng mới, năng lượng. Một lực đẩy vật dọc theo đường đi của nó thì thực hiện công lên vật, và công làm thay đổi một đại lượng gắn với chuyển động của vật, đó là động năng. Với một số lực, như trọng lực và lực đàn hồi của lò xo, công chỉ phụ thuộc vào điểm đầu và điểm cuối của vật. Lực như vậy tích trữ công dưới dạng thế năng, rồi trả lại. Khi đó tổng của hai dạng năng lượng không đổi, và độ cao của toa quyết định tốc độ của nó. Khoảng hụt dưới đường thẳng là công của lực ma sát và của không khí. Nó lấy đi một phần cơ năng và để lại phần đó dưới dạng nội năng của đường ray, bánh xe và không khí.

## Mục tiêu

Sau chương này, bạn có thể:

- tính công của một lực không đổi và của một lực thay đổi dọc theo đường đi, dưới dạng tích phân đường và dưới dạng diện tích dưới đồ thị lực theo quãng đường;
- rút ra định lí động năng từ định luật 2 Newton, và dùng nó để tìm một tốc độ hay một quãng đường phanh;
- xác định một lực có phải là lực thế hay không, tìm thế năng của nó, và tìm lại lực từ thế năng;
- dùng định luật bảo toàn cơ năng, và phương trình cân bằng năng lượng $\Delta E = W_\text{nc}$ khi có ma sát, để dự đoán một tốc độ trong phạm vi sai số của các dữ liệu đầu vào;
- đọc chuyển động của một vật từ giản đồ năng lượng: các điểm quay lui, các vị trí cân bằng, tính bền của chúng và tần số của các dao động nhỏ;
- tính công suất của một lực, và công suất mà một người đi xe đạp cần ở một tốc độ cho trước.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích vô hướng, quy tắc đạo hàm hàm hợp và tích phân đường của Math 3.0, các lực của Chương 4 và các hệ của Chương 5. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:work-ready
1. Tính tích vô hướng của $\mathbf{a} = (3, 4)$ và $\mathbf{b} = (2, -1)$, và côsin của góc giữa chúng. (math3:S23, Chương 3)
2. Tốc độ $v(t)$ của một vật thay đổi theo thời gian. Viết đạo hàm của $v^2$ theo thời gian. (math3:N1, Chương 7, quy tắc đạo hàm hàm hợp)
3. Một đường $C$ đi từ $(0, 0)$ đến $(1, 1)$ dọc theo đường thẳng $y = x$. Tính $\int_C (y\,\mathrm{d}x + x\,\mathrm{d}y)$. (math3:N2, Chương 12)
4. Một vật khối lượng \qty{2.0}{kg} trượt trên sàn với $\mu_k = 0{,}25$. Độ lớn của lực ma sát tác dụng lên vật bằng bao nhiêu? (Chương 4, lực ma sát trượt)
5. Một quả bóng rơi từ trạng thái nghỉ qua độ cao \qty{5.0}{m}. Ở trường phổ thông, bạn đã tìm tốc độ của nó lúc chạm đất từ năng lượng. Tốc độ đó bằng bao nhiêu, với $g = \qty{9.81}{m/s^2}$? (S15, Chương 3)
:::

## Dự đoán

Hai vật nhỏ xuất phát từ A với cùng một tốc độ. Một vật trượt xuống theo một dốc thẳng. Vật kia trượt xuống theo một máng cong, máng này võng xuống thấp hơn rồi đi lên lại đến cùng điểm cuối B, như @fig:predict-two-tracks cho thấy. Bỏ qua ma sát và không khí.

::: figure fig:predict-two-tracks {fig=m1-06-predict-two-tracks width=0.8}
Hai máng từ A đến B. Máng trên là đường thẳng; máng dưới võng xuống dưới máng thẳng rồi leo trở lại B.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Vật nào đến B trước? Vật nào nhanh hơn ở B? @sec:conservation-of-energy trả lời câu hỏi thứ hai trong một dòng, và câu hỏi thứ nhất trong một đoạn văn.

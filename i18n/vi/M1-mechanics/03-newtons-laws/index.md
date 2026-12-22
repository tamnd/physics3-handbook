---
title: Các định luật Newton
source: content/M1-mechanics/03-newtons-laws/index.md
source_hash: "456d7cf7"
translator: agent:m1ch03
reviewed_by: ""
---

::: figure fig:opening-cart-tracks {fig=m1-03-opening-cart-tracks width=1 alt="Ba đường cong tốc độ theo thời gian cho cùng một xe đồ chơi sau một cú đẩy đến 1 mét trên giây. Trên thảm, tốc độ giảm về không sau hơn một giây một chút. Trên sàn nhẵn, tốc độ giảm về không sau khoảng bảy giây. Trên đệm khí, đường cong gần như nằm ngang."}
Một cú đẩy, ba mặt sàn. Cùng một xe đồ chơi rời tay với tốc độ \qty{1.0}{m/s}. Trên thảm, xe dừng sau \qty{1.25}{s}, còn trên sàn nhẵn, xe dừng sau \qty{6.7}{s}. Trên đệm khí, xe mất khoảng 1 phần trăm tốc độ khi đi hết đường ray dài \qty{2}{m}. Các đường cong được tính, không phải đo. Mỗi đường có một gia tốc hãm không đổi (0,80, 0,15 và \qty{0.005}{m/s^2}), cỡ bằng gia tốc mà video quay bằng điện thoại của một xe như vậy cho thấy. Sàn càng nhẵn, tốc độ giảm càng chậm.
:::

Đẩy một xe đồ chơi một lần trên thảm, xe dừng lại sau hơn nửa mét một chút. Đẩy nó y như thế trên sàn nhẵn, xe lăn qua cả căn phòng. Đặt một xe trượt lên đệm khí, nơi một lớp không khí mỏng nâng xe khỏi thanh kim loại, xe đến đầu kia với tốc độ gần bằng tốc độ ban đầu. @fig:opening-cart-tracks vẽ tốc độ theo thời gian trong ba trường hợp.

Kinh nghiệm hằng ngày nói rằng một vật đang chuyển động sẽ tự dừng lại, và phải đẩy thì vật mới tiếp tục chuyển động. Ba đường cong lại nói khác. Sàn cọ xát càng nhiều thì xe chậm lại càng nhanh, sàn cọ xát càng ít thì xe chậm lại càng ít. Vậy xe làm gì khi không có gì cọ xát cả? Nếu câu trả lời là "xe đi mãi với cùng một tốc độ", thì chuyển động không cần nguyên nhân. Chỉ sự thay đổi chuyển động mới cần nguyên nhân. Nguyên nhân đó là lực.

Isaac Newton biến ý tưởng này thành ba định luật, công bố năm 1687, và chương này đi theo ông. Định luật 1 cho biết một vật làm gì khi không có lực nào tác dụng lên nó, và chỉ ra những hệ quy chiếu trong đó các định luật đúng. Định luật 2 cho biết lực làm thay đổi vận tốc của vật như thế nào: $\mathbf{F}_\text{net} = m\mathbf{a}$. Định luật 3 nói rằng lực luôn xuất hiện thành từng cặp, mỗi lực tác dụng lên một trong hai vật. Hai lực như vậy tạo thành một cặp lực tương tác. Với ba định luật và một giản đồ lực, bạn dự đoán được chuyển động của một vật khi biết các lực tác dụng lên nó, rồi kiểm tra dự đoán bằng một chiếc điện thoại đặt trên xe.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu ba định luật Newton và các hệ quy chiếu trong đó chúng đúng, cùng với độ lớn của sai số khi coi mặt đất là một hệ quy chiếu như vậy;
- vẽ đúng giản đồ lực cho từng vật của một hệ các vật nối với nhau, và gọi tên lực đi cặp với mỗi lực;
- viết $\mathbf{F}_\text{net} = m\mathbf{a}$ thành một phương trình vi phân, và giải nó khi lực phụ thuộc vào thời gian, vào vận tốc hay vào vị trí;
- giải phương trình chuyển động bằng phương pháp Euler, và cho biết sai số của nó phụ thuộc vào bước thời gian như thế nào;
- kiểm tra $F = ma$ bằng một điện thoại trên xe với sai số 2 phần trăm, và khớp mô hình của một vận động viên chạy cự li ngắn với thời gian từng đoạn của một cuộc đua thật.

## Bạn đã sẵn sàng chưa?

Hãy trả lời các câu hỏi sau trước khi bắt đầu. Nếu chưa trả lời được, hãy đọc lại phần ghi ở cuối câu hỏi. Đáp số nằm ở đầu phần lời giải của chương này.

::: check chk:ready-newtons-laws
1. Một quyển sách nằm trên bàn. Vẽ các lực tác dụng lên quyển sách bằng mũi tên, và cho biết vật nào tác dụng mỗi lực. (S14, Chương 8: giản đồ lực ở trường phổ thông.)
2. Hai lực \qty{3}{N} và \qty{4}{N} tác dụng lên một vật và vuông góc với nhau. Tổng của chúng có độ lớn bao nhiêu? (Chương 2 của tập này: tổng các vectơ.)
3. Một vật chuyển động theo $x(t) = 2t^2 - t$, với $x$ tính bằng mét và $t$ tính bằng giây. Vận tốc và gia tốc của vật tại $t = \qty{1}{s}$ bằng bao nhiêu? (Chương 1 của tập này.)
4. Giải $\mathrm{d}v/\mathrm{d}t = -v/\tau$ với $v(0) = v_0$, trong đó $\tau$ là một hằng số. (math3:N1, Chương 17: phương trình tách biến.)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi sau và giữ lại. Một chiếc xe trên đường ray nằm ngang được đẩy một cú ngắn rồi tự chạy. Vẽ đồ thị tốc độ của xe theo thời gian sau cú đẩy, khi đường ray không có ma sát và không có không khí. Dùng các hệ trục để trống trong @fig:predict-cart. Sau đó vẽ đồ thị thứ hai cho một đường ray có ma sát.

::: figure fig:predict-cart {fig=m1-03-predict-cart width=0.8 alt="Hai hệ trục trống, tốc độ theo thời gian, mỗi hệ trục nằm dưới một xe trên đường ray nằm ngang, xe được đẩy một cú ngắn tại thời điểm không."}
Vẽ dự đoán của bạn ở đây: tốc độ của xe theo thời gian sau một cú đẩy tại $t = 0$, (a) trên đường ray không có ma sát và (b) trên đường ray có ma sát. @sec:first-law quay lại với các đồ thị của bạn.
:::

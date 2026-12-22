---
title: Sự tắt dần
source: content/M2-oscillations-and-waves/02-damping/index.md
source_hash: "0ce96481"
translator: agent
reviewed_by: ""
---

::: figure fig:dmp-opening {fig=m2-02-opening width=1}
Ba dao động tắt dần, trên cùng một trục thời gian dài 20 s. Một chiếc xích đu có chiều dài 2,5 m còn giữ gần hai phần ba biên độ sau 20 s. Một dây đàn guitar ở 196 Hz dao động quá nhiều chu kì để vẽ được, nên dải nằm giữa hai đường bao của nó được tô màu; nốt nhạc gần như tắt hẳn sau 5 s. Thân một chiếc ô tô trên lò xo và giảm xóc của nó nảy lên một lần sau một cú xóc và đứng yên sau khoảng 1,5 s.
:::

Đẩy một đứa trẻ trên xích đu rồi thôi đẩy. Chiếc xích đu còn đung đưa thêm một phút hay lâu hơn, nhưng mỗi lần đưa lại nhỏ hơn lần trước một chút, và cuối cùng nó đứng yên. Một dây đàn guitar được gảy chỉ ngân trong vài giây. Một chiếc ô tô đi qua chỗ xóc thì nhún một lần rồi thôi. Cả ba đều là dao động tử, và trong Chương 1 một dao động tử dao động mãi mãi. Ở mỗi dao động tử này có một thứ gì đó lấy dần năng lượng đi, và @fig:dmp-opening cho thấy tốc độ mất năng lượng của chúng khác nhau tới cả trăm lần.

Câu hỏi của chương này là: vì sao một chiếc xích đu dừng lại, và làm sao chỉ bằng một con số ta nói được nó dừng nhanh đến đâu?

Trong @sec:dmp-decay, ta xem bản ghi dao động của một chiếc xích đu đang dừng dần, và các lực cản của M1, Chương 4, những lực lấy năng lượng của nó. Trong @sec:dmp-equation, ta thêm một lực cản tỉ lệ với vận tốc vào dao động tử của Chương 1 và giải phương trình mới bằng một hàm mũ có số mũ phức. Trong @sec:dmp-regimes, ta tìm ra ba kiểu chuyển động: dao động nhiều lần rồi mới tắt, từ từ trở về mà không dao động lần nào, và ranh giới giữa hai kiểu đó. Ta thấy vì sao bộ đóng cửa tự động và hệ thống treo của ô tô được chỉnh gần ranh giới đó. Trong @sec:dmp-energy-q, ta theo dõi năng lượng và tìm ra con số mà câu hỏi cần, hệ số phẩm chất $Q$. Nó đếm số lần dao động mà một dao động tử thực hiện trước khi mất phần lớn năng lượng. Số lần này đi từ dưới 1 với bộ đóng cửa tới hàng tỉ với các sợi treo gương của một máy dò sóng hấp dẫn. Trong @sec:dmp-friction-laws, ta chuyển sang ma sát khô và lực cản bậc hai, là những lực không lấy đi cùng một tỉ lệ trong mỗi lần đưa, và tìm cách nhận ra lực từ hình dạng của một bản ghi tắt dần. Trong @sec:dmp-decay-lab, một chai cát dao động trong không khí và trong nước, và các bản ghi tắt dần của nó cho thấy cả hai định luật. @sec:dmp-misconceptions gom lại năm quan niệm sai về sự tắt dần.

## Mục tiêu

- Viết phương trình của một dao động tử tắt dần có lực cản bậc nhất, và giải nó khi tắt dần yếu, tới hạn và mạnh.
- Định nghĩa hệ số tắt dần $\gamma$ và hệ số phẩm chất $Q$. Tìm $Q$ từ một bản ghi tắt dần bằng hai cách: từ đường bao, và từ số chu kì mà sau đó biên độ chỉ còn $e^{-\pi}$ giá trị ban đầu.
- Chọn độ tắt dần cho một bộ đóng cửa hay một đồng hồ đo, và giải thích lựa chọn đó.
- Tìm năng lượng mất đi trong mỗi chu kì, và liên hệ nó với $Q$.
- Dùng giảm lượng lôga để đọc $\gamma$ và $Q$ từ các cực đại của một bản ghi.
- Phân biệt lực cản bậc nhất, ma sát khô và lực cản bậc hai từ hình dạng của một bản ghi tắt dần, và tìm hằng số của mỗi loại.
- Đo sự tắt dần của một con lắc trong không khí và trong nước, và tìm $Q$ và hệ số cản của nó.

## Kiến thức cần có

Bạn cần vật nặng gắn lò xo, $m\ddot{x} = -kx$, và nghiệm của nó trong M1, Chương 4 (@eq:oscillator và @der:oscillator-solution), cùng với các lực cản của chương đó (@mod:drag). Từ Chương 1 của tập này, bạn cần biên độ, pha, năng lượng $\tfrac12 kA^2$ của một dao động tử, và hàm mũ phức $e^{i\theta} = \cos\theta + i\sin\theta$. Phần toán là phương trình vi phân tuyến tính cấp hai hệ số hằng, math3:N1, Chương 17, và số phức, math3:S23.

## Bạn đã sẵn sàng chưa?

::: check chk:dmp-ready
1. Một vật khối lượng $\qty{0.50}{kg}$ treo vào một lò xo có $k = \qty{20}{N/m}$. Tìm tần số góc $\omega_0$ và chu kì của nó. Nếu chưa chắc, hãy đọc lại M1, Chương 4.
2. Một vật chuyển động trong một chất lưu với lực cản $F = -bv$. Đơn vị của $b$ là gì?
3. Viết $e^{(-1 + 2i)t}$ dưới dạng một hàm mũ thực nhân với $\cos 2t + i\sin 2t$, và cho biết phần thực của nó.
4. Giải $\mathrm{d}y/\mathrm{d}t = -y/\tau$ với $y(0) = y_0$. Sau bao lâu thì $y = y_0/e$?
:::

Đáp án nằm trong phần lời giải ở cuối chương.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Bạn tăng dần lực cản tác dụng lên một vật gắn lò xo. Nó có trở về vị trí cân bằng mỗi lúc một nhanh hơn không, hay có một độ tắt dần tốt nhất?
2. Một chiếc xích đu mất một phần tư năng lượng trong mỗi lần đưa. Nó có mất một phần tư biên độ trong mỗi lần đưa không?
3. Sự tắt dần làm các dao động nhỏ đi. Nó có làm chúng chậm đi không, và chậm đi bao nhiêu?
4. Một vật gắn lò xo trượt trên một mặt bàn có ma sát. Nó có dao động mãi với những lần đưa mỗi lúc một nhỏ hơn không, hay nó dừng lại?

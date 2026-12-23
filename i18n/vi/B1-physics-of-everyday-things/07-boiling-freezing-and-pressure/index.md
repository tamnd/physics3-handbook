---
title: Sôi, đông đặc và áp suất
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/index.md
source_hash: "f7cfb8ed"
translator: agent
reviewed_by: ""
---

::: figure fig:bol-opening {fig=b1-07-opening width=1}
Một nồi nước đang sôi trên bếp du lịch ở đỉnh Phan Xi Păng, độ cao $\qty{3143}{m}$, với một nhiệt kế trong nước. Nhiệt kế chỉ $\qty{89.5}{°C}$, là nhiệt độ sôi ở áp suất của khí quyển chuẩn tại đó. Bên phải, một thang độ cao đánh dấu Hà Nội, Đà Lạt, Phan Xi Păng và Everest, kèm nhiệt độ sôi của nước ở mỗi nơi. Hình vẽ không theo tỉ lệ.
:::

Những người nấu ăn trên Phan Xi Păng thấy nước sôi sớm hơn ở nhà, vậy mà cơm vẫn sượng. Một nhiệt kế trong nồi cho biết lí do: nước sôi ở khoảng $\qty{90}{°C}$, không phải $\qty{100}{°C}$ (@fig:bol-opening). Nồi nước đang sôi không phải lúc nào cũng ở cùng một nhiệt độ, vì con số trên nhiệt kế phụ thuộc vào không khí phía trên nồi.

Vậy câu hỏi của chương này là: vì sao nước sôi ở khoảng $\qty{90}{°C}$ trên Phan Xi Păng? Câu trả lời cần ba ý. Không khí ép lên mặt nước bằng trọng lượng của lớp không khí phía trên, và trên núi lớp ấy ít hơn. Các phân tử rời khỏi nước ở mọi nhiệt độ, và hơi của chúng có một áp suất tăng nhanh theo nhiệt độ. Nước sôi khi áp suất hơi của nó bằng áp suất không khí.

Trước hết ta tìm áp suất không khí ở một độ cao, từ trọng lượng của không khí và từ khí quyển chuẩn. Sau đó ta theo dõi năng lượng làm tan nước đá và làm sôi nước. Ta cũng xem vì sao nước bay hơi ở nhiệt độ thấp hơn nhiều so với nhiệt độ sôi. Tiếp theo ta tìm nhiệt độ sôi từ áp suất, bằng dữ liệu của nước và bằng phương trình Clausius-Clapeyron. Nồi áp suất dùng cùng ý ấy theo chiều ngược lại: nó tăng áp suất, nên nước sôi nóng hơn và thức ăn chín nhanh hơn. Muối làm điều ngược lại với nước đá: nó hạ điểm đông đặc, nên nước đá trộn muối lạnh hơn $\qty{0}{°C}$. Một bài thực hành với một cái nồi, một nhiệt kế và một điện thoại đo nhiệt độ sôi ở nơi bạn sống.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích áp suất không khí là trọng lượng của lớp không khí phía trên;
- tìm áp suất ở một độ cao bằng độ cao thang và bằng khí quyển chuẩn;
- mô tả sự nóng chảy, sự sôi và sự bay hơi, và tìm năng lượng mỗi quá trình cần từ nhiệt ẩn;
- giải thích sự sôi là lúc áp suất hơi bão hòa bằng áp suất phía trên mặt nước;
- tìm nhiệt độ sôi ở một độ cao từ dữ liệu của nước và từ phương trình Clausius-Clapeyron, cùng các điều kiện của phương trình;
- giải thích nồi áp suất, tìm nhiệt độ trong nồi từ quả nặng trên van, và ước lượng vì sao nồi nấu nhanh hơn;
- giải thích vì sao muối hạ điểm đông đặc của nước, và vì sao nước đá trộn muối lạnh hơn $\qty{0}{°C}$;
- đo nhiệt độ sôi của nước và áp suất không khí ở nhà, rồi so sánh chúng với đường cong bão hòa.

## Bạn đã sẵn sàng chưa?

Chương này dùng áp suất là lực trên diện tích, khí lí tưởng, nhiệt ẩn, hàm mũ và hàm lôgarit. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại chỗ ghi sau câu hỏi.

::: check chk:bol-ready
1. Một cuốn sách $\qty{2.0}{kg}$ nằm phẳng trên bàn và tiếp xúc với mặt bàn trên diện tích $\qty{0.050}{m^2}$. Nó gây áp suất bao nhiêu lên mặt bàn? (T1, @eq:gas-pressure)
2. Hãy tìm khối lượng riêng của không khí ở $\qty{101.3}{kPa}$ và $\qty{15}{°C}$, với khối lượng mol $M = \qty{0.0290}{kg/mol}$. (T1, @eq:gas-density)
3. Cần bao nhiêu nhiệt để làm tan $\qty{0.20}{kg}$ nước đá ở $\qty{0}{°C}$? (T1, @eq:cal-latent)
4. Giải $e^{-x} = 0{,}68$ để tìm $x$, và tìm $\ln 2$.
5. Cần bao nhiêu nhiệt để làm nóng $\qty{0.50}{kg}$ nước từ $\qty{20}{°C}$ lên $\qty{100}{°C}$, với $c = \qty{4184}{J/(kg K)}$? (@eq:cok-heat)
:::

## Dự đoán

Một nồi nước sôi trên bếp ga ở Hà Nội. Người nấu vặn lửa lên to hết cỡ.

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Nước trong nồi có nóng hơn trước không, và nếu không thì lửa to hơn thay đổi điều gì? Sau đó cũng nồi ấy được mang lên đỉnh Phan Xi Păng. Nước trong nồi sôi ở $\qty{100}{°C}$, ở khoảng $\qty{90}{°C}$ hay ở khoảng $\qty{80}{°C}$? @sec:bol-phase-changes trả lời câu thứ nhất, còn @sec:bol-boiling-point trả lời câu thứ hai.

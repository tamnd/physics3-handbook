---
title: Bài tập
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/exercises.md
source_hash: "5c3f1e16"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Lấy $g = \qty{9.81}{m/s^2}$. Mỗi mômen quán tính thuộc về một vật cùng với một trục quay, nên mỗi lần hãy nói rõ trục quay. Thanh nhẹ hay sợi dây nhẹ không có khối lượng. Bạn có thể bỏ qua ma sát ở trục và lực cản của không khí, trừ khi bài cho chúng. Hãy dùng góc quay đo bằng radian.

## Khối lượng và vị trí của khối lượng

::: exercise exr:moi-three-masses (Ba vật trên một thanh) {level=1 kind=computation}
Ba vật nhỏ nằm trên một thanh nhẹ dài \qty{0.80}{m}, @fig:moi-exr-three-masses. Vật \qty{0.30}{kg} ở đầu A, vật \qty{0.60}{kg} ở B, cách A \qty{0.40}{m}, và vật \qty{0.20}{kg} ở đầu kia C. Thanh có thể quay quanh trục đi qua A hoặc quanh trục đi qua B, mỗi trục đều vuông góc với thanh. (a) Tìm mômen quán tính của thanh và các vật đối với trục đi qua A. (b) Tìm mômen quán tính đó đối với trục đi qua B. (c) Cho biết thanh khó quay hơn quanh trục nào, và khó hơn bao nhiêu lần.
:::

::: figure fig:moi-exr-three-masses {fig=s15-11-exr-three-masses width=0.8}
Thanh nhẹ của @exr:moi-three-masses với ba vật. Hai trục quay, qua A và qua B, vuông góc với mặt giấy.
:::

::: exercise exr:moi-sliding-weights (Các quả nặng trượt ra ngoài) {level=2 kind=computation}
Một thanh nhẹ dài \qty{1.0}{m} quay quanh trục thẳng đứng đi qua trung điểm của nó. Hai quả nặng nhỏ \qty{0.40}{kg} nằm trên thanh, mỗi bên một quả, mỗi quả cách trục \qty{0.10}{m}. Động cơ tác dụng lên thanh một mômen lực \qty{0.20}{N m}, ngược chiều kim đồng hồ khi nhìn từ trên xuống. (a) Tìm mômen quán tính và gia tốc góc của thanh. (b) Thanh được cho dừng lại, và hai quả nặng được dời ra hai đầu thanh, cách trục \qty{0.50}{m}. Chúng được giữ ở đó, và động cơ lại làm thanh quay với cùng mômen lực. Tìm mômen quán tính mới và gia tốc góc mới. (c) Cho biết cách xếp nào khó quay hơn. (d) Khoảng cách của mỗi quả nặng tăng gấp năm lần. Giải thích vì sao mômen quán tính tăng gấp 25 lần.
:::

## Các vật trong bảng

::: exercise exr:moi-table-bodies (Ba vật trong bảng) {level=1 kind=computation}
Dùng @tbl:moi-shapes để tìm mômen quán tính của mỗi vật. (a) Mặt bàn xoay của thợ gốm là một đĩa đặc \qty{8.0}{kg}, bán kính \qty{0.25}{m}. Tìm mômen quán tính của nó đối với trục của nó. (b) Quả bóng đá gần giống một quả cầu rỗng thành mỏng \qty{0.43}{kg}, bán kính \qty{0.11}{m}. Tìm mômen quán tính của nó đối với trục đi qua tâm. (c) Thước mét là một thanh mỏng \qty{0.15}{kg}, dài \qty{1.00}{m}. Tìm mômen quán tính của thước đối với trục vuông góc với thước đi qua trung điểm. Tìm cả mômen quán tính đối với trục vuông góc với thước đi qua một đầu.
:::

::: exercise exr:moi-bicycle-wheel (Bánh xe đạp) {level=2 kind=estimation}
Bài này đòi một ước lượng, không đòi giá trị chính xác. Vành và lốp của một bánh xe đạp có khối lượng \qty{1.2}{kg}, và phần lớn khối lượng này cách trục khoảng \qty{0.33}{m}. (a) Coi vành và lốp là một vòng mỏng, và bỏ qua các nan hoa và moay ơ. Ước lượng mômen quán tính của bánh xe đối với trục của nó. (b) Bánh xe có 36 nan hoa, mỗi nan \qty{7.0}{g} và dài \qty{0.30}{m}. Coi mỗi nan hoa là một thanh mỏng quay quanh một đầu ở trục. Ước lượng mômen quán tính của tất cả các nan hoa gộp lại. (c) Tìm phần các nan hoa thêm vào ước lượng ở câu (a), tính theo phần trăm. Cho biết ước lượng ở câu (a) có hợp lí không.
:::

## Định luật 2 Newton cho chuyển động quay

::: exercise exr:moi-roundabout (Đẩy đu quay) {level=2 kind=context}
Đu quay ở sân chơi gần giống một đĩa đặc \qty{200}{kg}, bán kính \qty{1.5}{m}. Nó quay trên một trục thẳng đứng đi qua tâm, và lúc đầu đứng yên. Một người chạy bên cạnh và đẩy vào vành của nó bằng một lực không đổi \qty{60}{N}. Lực hướng dọc theo vành, ngược chiều kim đồng hồ khi nhìn từ trên xuống. (a) Tìm mômen quán tính của đu quay và mômen của lực đẩy đối với trục. (b) Tìm gia tốc góc. (c) Tìm thời gian đu quay quay hết vòng trọn vẹn đầu tiên. (d) Tìm vận tốc góc của nó ở cuối vòng đó, và tốc độ của vành.
:::

::: exercise exr:moi-wheel-data (Tìm mômen quán tính của bánh xe từ số liệu) {level=2 kind=data}
Một bánh xe quay trên một trục cố định, với ma sát nhỏ. Một sợi dây nhẹ quấn quanh vành bánh xe, bán kính \qty{0.050}{m}, và một vật khối lượng $m$ treo ở đầu tự do. Một cổng quang cho gia tốc $a$ của vật đang rơi. Với $m = 0{,}10$; 0,20 và \qty{0.30}{kg}, các số đọc là $a = 0{,}88$; 1,65 và \qty{2.25}{m/s^2}, @fig:moi-exr-wheel-data. Đây là các số đọc mô phỏng: máy tính tạo ra chúng để cho thấy một lần đo như vậy cho kết quả gì. (a) Xuất phát từ @eq:moi-pulley, chứng tỏ rằng $I = m R^2 (g/a - 1)$. (b) Tìm $I$ từ mỗi số đọc, và giá trị trung bình của ba giá trị. (c) Khối lượng tăng gấp ba, từ \qty{0.10}{kg} lên \qty{0.30}{kg}. Tìm số lần $a$ tăng, và cho biết vì sao nó nhỏ hơn ba. (d) Dùng $I$ trung bình để dự đoán $a$ với vật \qty{0.40}{kg}.
:::

::: figure fig:moi-exr-wheel-data {fig=s15-11-exr-wheel-data width=0.8}
Các số đọc mô phỏng của @exr:moi-wheel-data: gia tốc của vật đang rơi với ba vật treo khác nhau trên cùng một bánh xe. Đường nét đứt đi từ gốc toạ độ qua điểm thứ nhất, như thể $a$ tăng tỉ lệ với $m$.
:::

## Chuyển động lăn

::: exercise exr:moi-bowling-ball (Quả bóng bowling trên đường dốc) {level=2 kind=context}
Một quả bóng bowling \qty{7.0}{kg}, bán kính \qty{0.11}{m}, bắt đầu từ trạng thái nghỉ ở đỉnh một đường dốc. Nó lăn không trượt và mất độ cao \qty{0.60}{m}. Bạn có thể coi nó là một quả cầu đặc đồng chất. (a) Tìm tốc độ và vận tốc góc của quả bóng ở chân dốc. (b) Tìm động năng của nó ở chân dốc, và tách động năng thành phần của tâm và phần quay. (c) Với đĩa đặc và vòng lăn không trượt, tìm tỉ lệ của động năng quay trong toàn bộ động năng. Xếp quả bóng, đĩa và vòng theo tỉ lệ này, từ lớn nhất đến nhỏ nhất.
:::

::: exercise exr:moi-pipe-race (Trụ đặc và ống) {level=3 kind=derivation}
(a) Dùng @eq:moi-slope-a để chứng tỏ rằng vật lăn không trượt không bao giờ có gia tốc xuống dốc lớn hơn $g\sin\theta$. Cho biết khi nào hai gia tốc bằng nhau. (b) Một tấm ván dài \qty{2.0}{m} nghiêng 8,0° so với phương ngang. Một trụ đặc và một ống thành mỏng cùng bắt đầu từ trạng thái nghỉ ở đỉnh ván. Cả hai lăn không trượt. Tìm gia tốc của mỗi vật, và thời gian mỗi vật lăn tới chân ván. (c) Tìm quãng đường ống đã lăn xuống dọc tấm ván khi trụ tới chân ván. (d) Viết đáp số của câu (c) dưới dạng tỉ lệ với chiều dài tấm ván. Chứng tỏ rằng tỉ lệ này không phụ thuộc vào chiều dài cũng như vào góc nghiêng.
:::

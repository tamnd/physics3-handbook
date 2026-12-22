---
title: Cơ thể người như một động cơ
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/index.md
source_hash: "61f6fe9a"
translator: agent
reviewed_by: ""
---

::: figure fig:bdy-opening {fig=b1-04-opening width=1}
Một người chạy ngay sau khi chạy, được vẽ theo kiểu một bức ảnh của camera hồng ngoại. Màu càng đậm, da càng ấm, từ khoảng $\qty{22}{°C}$ của không khí tới khoảng $\qty{34}{°C}$ của thân mình và đầu. Bức tranh là một hình vẽ với các nhiệt độ mô hình, không phải một bức ảnh và không phải một phép đo.
:::

Hãy hướng một camera hồng ngoại vào một người chạy sau một lần chạy nặng, và cơ thể sáng lên trên màn hình, nổi trên nền căn phòng mát (@fig:bdy-opening). Thân mình và đầu ấm nhất; bàn tay và bàn chân mát hơn. Mỗi mét vuông da ấm phát ra bức xạ hồng ngoại và làm ấm lớp không khí tiếp xúc với nó. Tất cả nhiệt này đến từ thức ăn mà người chạy đã ăn. Chỉ một phần năng lượng của thức ăn đã đưa người chạy đi dọc con đường. Phần còn lại trở thành nhiệt, và cơ thể phải thải nó ra.

Câu hỏi của chương này là: cơ thể bạn tạo ra công suất bao nhiêu, và công suất đó đi đâu? Để trả lời, chúng ta xem cơ thể như một động cơ. Thức ăn là nhiên liệu. Các cơ biến một phần năng lượng của nó thành công. Phần còn lại trở thành nhiệt, thoát ra qua da và hơi thở. Cơ thể giữ phần lõi của nó ở gần $\qty{37}{°C}$, nên trong một ngày nhiệt thoát ra phải bằng nhiệt tạo ra.

Chương đi theo thứ tự này. Trước hết chúng ta đọc năng lượng trên một nhãn thực phẩm và đổi thức ăn của một ngày thành một công suất trung bình. Sau đó chúng ta tìm công suất của cơ thể khi nghỉ và khi hoạt động, từ một công thức thực nghiệm và từ các bảng. Rồi chúng ta tìm hiệu suất của các cơ và thấy vì sao đi bộ chuyển thành chạy ở một tốc độ nhất định. Tiếp theo chúng ta cân bằng nhiệt của cơ thể khi lạnh, khi có gió và khi nóng. Cuối cùng chúng ta tìm công suất của tim và năng lượng mà mỗi lít oxi cho. Một bài thực hành tìm công suất của một bài thử bước bậc bằng một chiếc điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- đọc năng lượng trên một nhãn thực phẩm theo kilôjun và kilôcalo, và so sánh nó với công của một lần leo;
- ước lượng tốc độ chuyển hoá cơ bản của một người từ một công thức thực nghiệm, và công suất của một hoạt động từ giá trị MET của nó;
- tìm hiệu suất của các cơ khi đạp xe và khi leo, và giải thích vì sao phần lớn năng lượng của thức ăn trở thành nhiệt;
- giải thích vì sao đi bộ chuyển thành chạy gần một giá trị cố định của số Froude $v^2/(gL)$;
- cân bằng nhiệt của cơ thể: đối lưu, bức xạ và mồ hôi, và giải thích vì sao gió và độ ẩm có vai trò quan trọng;
- tính công suất của tim và công suất của cơ thể từ lượng oxi mà nó dùng.

## Bạn đã sẵn sàng chưa?

Chương này dùng công, thế năng và công suất của M1, gia tốc hướng tâm của M1 và định luật bức xạ của vật đen của Q1. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:bdy-ready
1. Một người $\qty{60}{kg}$ leo một cầu thang cao $\qty{3.0}{m}$. Trọng lực thực hiện lên người đó một công bằng bao nhiêu? (M1, @eq:work-gravity)
2. Người ở câu 1 leo cầu thang đó trong $\qty{6.0}{s}$. Công suất trung bình cần để nâng cơ thể lên là bao nhiêu? (M1, @eq:power)
3. Một vật chuyển động với tốc độ $\qty{2.0}{m/s}$ trên một đường tròn bán kính $\qty{0.90}{m}$. Gia tốc hướng tâm của nó là bao nhiêu? (M1, @eq:centripetal-acceleration)
4. Một vật đen có nhiệt độ $\qty{306}{K}$. Mỗi mét vuông bề mặt của nó bức xạ một công suất bằng bao nhiêu? (Q1, @eq:bbr-stefan)
5. Hãy viết $\qty{30}{min}$ và một ngày theo giây.
:::

## Dự đoán

@fig:bdy-predict cho thấy hai câu hỏi. Bên trái, một người $\qty{60}{kg}$ ăn một quả chuối $\qty{118}{g}$ và leo cầu thang của một toà nhà. Bên phải, một người đi xe đạp đạp mạnh, và công suất từ thức ăn chia thành công lên bàn đạp và nhiệt.

::: figure fig:bdy-predict {fig=b1-04-predict width=0.85}
Bên trái: một quả chuối $\qty{118}{g}$ bên cạnh một toà nhà nhiều tầng. Một người $\qty{60}{kg}$ có thể leo bao nhiêu tầng với năng lượng của quả chuối? Bên phải: công suất từ thức ăn của một người đi xe đạp chia thành công và nhiệt. Mỗi phần nhận bao nhiêu? Hình vẽ không theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Quả chuối có thể nâng người đó lên một tầng, mười tầng hay một trăm tầng? Một người đi xe đạp biến phần lớn công suất từ thức ăn thành công, khoảng một nửa, hay chỉ một phần nhỏ? @sec:bdy-food-energy trả lời câu hỏi thứ nhất, và @sec:bdy-efficiency trả lời câu hỏi thứ hai.

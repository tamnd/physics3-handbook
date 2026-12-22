---
title: Sóng điện từ
source: content/E1-electricity-and-magnetism/13-em-waves/index.md
source_hash: "6994b003"
translator: agent:e1ch13
reviewed_by: ""
---

::: figure fig:emw-opening {fig=e1-13-opening width=1 interactive=spectrum-slider}
Phổ điện từ trên một thang bước sóng, từ sóng vô tuyến dài một kilômét đến tia gamma ngắn hơn một hạt nhân. Mỗi bậc của thang là một thừa số 1000. Phía trên thang: một nguồn của mỗi loại sóng. Phía dưới: một vật có cỡ khoảng bằng bước sóng. Phần nhìn thấy, những màu mà mắt thấy được, là dải hẹp ở giữa.
:::

Một chiếc radio, một ngọn đèn và một ống tia X dường như chẳng có gì chung. Chiếc radio bắt tín hiệu từ một cột ăng ten cách xa nhiều kilômét. Ngọn đèn chiếu sáng một căn phòng. Ống tia X chụp ảnh xương của một bàn tay. Thế nhưng đằng sau cả ba là cùng một thứ: một khuôn mẫu của điện trường và từ trường chuyển động trong không gian với tốc độ \const{c}. Khác biệt duy nhất là độ dài của khuôn mẫu, tức bước sóng. @fig:emw-opening đặt chúng trên cùng một thang. Sóng vô tuyến dài bằng một tòa nhà, ánh sáng ngắn bằng một vi khuẩn, và tia X ngắn bằng một nguyên tử.

Câu hỏi của chương này là: ánh sáng là gì? Trước năm 1860, ánh sáng là một bí ẩn riêng, với những định luật riêng về phản xạ, khúc xạ và màu sắc. Điện và từ chẳng liên quan gì đến nó. Rồi Maxwell thêm dòng điện dịch vào định luật Ampère (@sec:mxw-displacement), và bốn phương trình tiên đoán các sóng của trường, với một tốc độ do hai hằng số đo trong phòng thí nghiệm quyết định. Tốc độ đó là tốc độ ánh sáng. Năm 1888, Hertz tạo ra những sóng như vậy bằng một tia lửa điện và một vòng dây, và đo bước sóng của chúng [@hertz1888].

Chương này suy ra các sóng từ các phương trình. Bạn sẽ thấy hai trường của một sóng vuông góc với hướng truyền và vuông góc với nhau, và thấy sóng mang theo năng lượng và động lượng. Một chùm ánh nắng mang hơn một kilôoát qua mỗi mét vuông, và nó tác dụng lực lên vật mà nó chiếu vào. Bạn sẽ kiểm tra định luật của kính phân cực bằng một chiếc điện thoại và đo tốc độ ánh sáng bằng một lò vi sóng.

## Mục tiêu

Sau chương này, bạn có thể:

- suy ra phương trình sóng cho $\mathbf{E}$ và $\mathbf{B}$ từ các phương trình Maxwell trong chân không, và tính tốc độ $1/\sqrt{\mu_0\varepsilon_0}$ của nó;
- kiểm tra rằng một khuôn mẫu $f(z - ct)$ là nghiệm của phương trình sóng, và tìm từ trường đi kèm một điện trường cho trước;
- mô tả một sóng phẳng: $\mathbf{E}$, $\mathbf{B}$ và hướng truyền vuông góc với nhau từng đôi, $E = cB$, và ánh sáng phân cực thẳng, phân cực tròn và không phân cực;
- dùng định luật Malus cho một kính phân cực, và kiểm tra nó bằng màn hình điện thoại và một cặp kính râm;
- tính mật độ năng lượng, vectơ Poynting và cường độ của một sóng, và các trường của ánh nắng;
- tính động lượng và áp suất của ánh sáng, và lực đẩy của ánh nắng lên một cánh buồm Mặt Trời;
- đặt sóng vô tuyến, vi sóng, ánh sáng, tia X và tia gamma trên cùng một phổ, cùng với nguồn của chúng;
- đo tốc độ ánh sáng bằng sô-cô-la trong một lò vi sóng.

## Bạn đã sẵn sàng chưa?

Chương này dùng các phương trình Maxwell của @sec:mxw-equations, đạo hàm riêng, và năng lượng của điện trường ở Chương 4. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:emw-ready
1. Lấy $f(z, t) = \sin(kz - \omega t)$, với các hằng số $k$ và $\omega$. Tính $\partial f/\partial z$, $\partial f/\partial t$, $\partial^2 f/\partial z^2$ và $\partial^2 f/\partial t^2$. (math3:N2, Chương 4)
2. Cho $g(s)$ là một hàm một biến, và $s = z - ct$. Dùng quy tắc hàm hợp để viết $\partial g/\partial z$ và $\partial g/\partial t$ theo đạo hàm $g'(s)$. (math3:N2, Chương 5)
3. Viết bốn phương trình Maxwell tại một điểm, trong một miền không có điện tích và không có dòng điện. Hai phương trình nào liên hệ $\mathbf{E}$ với $\mathbf{B}$? (@sec:mxw-differential)
4. Tìm năng lượng trên một đơn vị thể tích của một điện trường \qty{1000}{V/m}. (Chương 4, @eq:pot-energy-density)
5. Một sóng trên sợi dây có tần số \qty{4.0}{Hz} và bước sóng \qty{0.50}{m}. Tốc độ truyền của sóng là bao nhiêu? (vật lí phổ thông, sóng)
:::

Đáp án nằm trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:emw-predict {fig=e1-13-predict width=0.9}
Hai hình của một sóng ánh sáng tại một thời điểm. Sóng truyền sang phải. Điện trường $\mathbf{E}$ vẽ bằng màu mực, hướng lên và xuống; từ trường $\mathbf{B}$ vẽ bằng màu nhấn, hướng vào và ra khỏi trang. (a) $\mathbf{B}$ lớn nhất ở nơi $\mathbf{E}$ lớn nhất. (b) $\mathbf{B}$ lớn nhất ở nơi $\mathbf{E}$ bằng không.
:::

@fig:emw-predict cho hai phỏng đoán về một sóng ánh sáng. Ở con lắc, năng lượng chuyển qua lại giữa chuyển động và độ cao: tốc độ lớn nhất ở nơi độ cao nhỏ nhất. Vì vậy có vẻ tự nhiên khi năng lượng của một sóng chuyển qua lại giữa $\mathbf{E}$ và $\mathbf{B}$, như ở hình (b). Hình nào đúng cho một sóng truyền trong chân không? Hãy viết ra câu trả lời của bạn và một lí do. @sec:emw-wave-equation và @sec:emw-plane-waves trả lời câu hỏi này, và @sec:emw-energy chỉ ra năng lượng của sóng nằm ở đâu.

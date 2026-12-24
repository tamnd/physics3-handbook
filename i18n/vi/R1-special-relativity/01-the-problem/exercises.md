---
title: Bài tập
source: content/R1-special-relativity/01-the-problem/exercises.md
source_hash: "4dfbf3ac"
translator: agent
reviewed_by: ""
---

## Nguyên lí tương đối

::: exercise exr:gal-predict-check {level=1 kind=computation}
Hãy xem lại câu trả lời bạn đã viết cho @fig:gal-predict. (a) Tốc độ của quả bóng so với mặt đường mà bạn tìm có phải là \qty{50}{m/s} không? (b) Bạn cho ánh sáng của đèn pha tốc độ bao nhiêu so với mặt đường? Theo quy tắc Galilei của @eq:gal-velocity, tốc độ đó vượt $c$ bao nhiêu phần $10^8$? (c) Câu trả lời của bạn cho ánh sáng có phụ thuộc vào môi trường mà ánh sáng đi qua không? Hãy cho biết @sec:gal-light-speed thêm vào điều gì.
:::

::: exercise exr:gal-pendulum-plane {level=1 kind=computation}
Con lắc dài \qty{0.50}{m} treo trong khoang máy bay. (a) Hãy tìm chu kì của nó trên mặt đất, với $g = \const{g}$. (b) Hãy tìm chu kì của nó trên máy bay khi bay bằng, với tốc độ \qty{250}{m/s} trên đường bay thẳng, nằm ngang. (c) Trong lúc chạy đà cất cánh, máy bay tăng tốc với gia tốc \qty{2.5}{m/s^2}. Khi đó con lắc đứng yên trong khoang lệch khỏi phương thẳng đứng một góc bao nhiêu?
:::

::: exercise exr:gal-earth-frame {level=2 kind=estimation}
Phòng thí nghiệm trên Trái Đất không hoàn toàn là hệ quy chiếu quán tính. (a) Hãy tìm gia tốc của Trái Đất hướng về Mặt Trời, từ tốc độ \qty{29.8}{km/s} và khoảng cách $\const{au}$ của nó. (b) Hãy tìm gia tốc của một điểm trên xích đạo hướng về trục Trái Đất, biết Trái Đất quay một vòng trong \qty{86164}{s} với bán kính $\const{R_E_mean}$. (c) Hãy cho cả hai dưới dạng phần của $g$. Vì sao thí nghiệm trên mặt bàn có thể coi hệ quy chiếu của mình là quán tính?
:::

## Phép biến đổi Galilei

::: exercise exr:gal-two-boosts {level=2 kind=derivation}
Hệ $S'$ chuyển động với tốc độ $v_1$ dọc trục $x$ của $S$, và hệ $S''$ chuyển động với tốc độ $v_2$ dọc trục $x'$ của $S'$. Cả ba gốc trùng nhau tại thời điểm không. Hãy dùng @eq:gal-transformation hai lần để tìm $x''$ và $t''$ theo $x$ và $t$. Hãy chứng tỏ rằng kết quả là phép biến đổi Galilei với tốc độ $v_1 + v_2$.
:::

::: exercise exr:gal-events {level=1 kind=computation}
Hai lần lóe sáng xảy ra trong hệ $S$ tại $x = 0$, $t = 0$ và tại $x = \qty{900}{m}$, $t = \qty{3.0}{s}$. (a) Hãy tìm tọa độ của chúng trong hệ $S'$ chuyển động với $v = \qty{300}{m/s}$. (b) Hai lần lóe sáng có gì đặc biệt trong $S'$? (c) Có hệ quy chiếu nào trong đó hai lần lóe sáng xảy ra cùng lúc không? Hãy giải thích bằng @eq:gal-transformation.
:::

::: exercise exr:gal-elastic {level=2 kind=computation}
Đĩa \qty{0.20}{kg} trượt với tốc độ \qty{3.0}{m/s} trên bàn đệm khí và va chạm trực diện với đĩa cùng khối lượng đang đứng yên. Va chạm là đàn hồi, nên đĩa thứ nhất dừng lại và đĩa thứ hai chạy tiếp với tốc độ \qty{3.0}{m/s}. (a) Hãy kiểm tra động lượng và động năng trước và sau va chạm trong hệ quy chiếu của mặt bàn. (b) Làm lại như vậy trong hệ chuyển động với vận tốc \qty{1.5}{m/s} dọc đường va chạm. (c) Trong hệ nào hai đĩa chỉ đơn giản đổi vận tốc cho nhau với dấu ngược lại? Hệ đó được gọi là gì trong M1?
:::

## Ánh sáng và ête

::: exercise exr:gal-cabin-sound {level=1 kind=computation}
Trong khoang máy bay đang bay bằng với tốc độ \qty{250}{m/s}, một hành khách ở phía trước vỗ tay; một hành khách ngồi sau \qty{30}{m} nghe thấy. (a) Âm thanh đi với tốc độ \qty{343}{m/s} so với cái gì? (b) Tiếng vỗ tay mất bao lâu để tới hành khách phía sau? (c) Nó mất bao lâu để tới hành khách ngồi trước \qty{30}{m}? Hãy giải thích các câu trả lời bằng nguyên lí tương đối.
:::

::: exercise exr:gal-wave-back {level=2 kind=derivation}
Thay $E_y = f(x' + (c + v)t')$ vào @eq:gal-wave-moving và chứng tỏ rằng đó là một nghiệm, với mọi hàm $f$. Sau đó chứng tỏ rằng $E_y = f(x' - ct')$ không phải là nghiệm trừ khi $v = 0$.
:::

::: exercise exr:gal-maxwell-spread {level=1 kind=data}
Bốn tốc độ trên @fig:gal-maxwell là 310 740 000; 314 858 000; 298 000 000 và 308 000 000 mét trên giây. (a) Hãy tìm độ chênh của mỗi tốc độ so với giá trị $c$ ngày nay, tính theo phần trăm. (b) Hãy tìm trung bình của ba giá trị quang học và độ tản mạn của chúng. (c) Maxwell có đúng khi cho rằng giá trị điện khớp với chúng không?
:::

## Gió ête

::: exercise exr:gal-swimmer {level=1 kind=computation}
@fig:gal-exr-swimmer cho thấy một người bơi với tốc độ \qty{1.25}{m/s} so với nước của dòng sông rộng \qty{60}{m} chảy với tốc độ \qty{0.75}{m/s}. (a) Chị phải bơi theo hướng nào để sang thẳng điểm đối diện? (b) Chị mất bao lâu để bơi sang rồi quay về? (c) Chị sẽ mất bao lâu để bơi ngược dòng \qty{60}{m} dọc bờ rồi quay về? Chuyến nào ngắn hơn, và ngắn hơn bao nhiêu phần?
:::

::: figure fig:gal-exr-swimmer {fig=r1-01-exr-swimmer width=0.8}
Dòng sông rộng \qty{60}{m} chảy sang phải với tốc độ \qty{0.75}{m/s}, cho @exr:gal-swimmer. Người bơi ở A bơi với tốc độ \qty{1.25}{m/s} so với nước. Đường 1 đi thẳng sang B rồi quay về; đường 2 đi ngược dòng \qty{60}{m} dọc bờ tới C rồi quay về.
:::

::: exercise exr:gal-unequal-arms {level=3 kind=derivation}
Hai nhánh của một giao thoa kế thật không thể làm bằng nhau tới một phần bước sóng. Cho nhánh dọc theo gió ête có chiều dài $L_1$ và nhánh vuông góc với gió có chiều dài $L_2$ (@fig:gal-exr-arms). (a) Với @eq:gal-times-small, hãy tìm $t_\parallel - t_\perp$ tới bậc $\beta^2$. (b) Xoay dụng cụ $90^\circ$, để nhánh dài $L_2$ nằm dọc theo gió. Hãy tìm hiệu mới. (c) Hãy chứng tỏ rằng độ thay đổi của hiệu là $(L_1 + L_2)\beta^2/c$, nên phép xoay vẫn cho thấy gió. Vì sao chiều dài không bằng nhau không làm hỏng phép thử?
:::

::: figure fig:gal-exr-arms {fig=r1-01-exr-arms width=0.8}
Giao thoa kế có hai nhánh không bằng nhau, cho @exr:gal-unequal-arms. Nhánh dài $L_1$ nằm dọc theo gió ête $v$ và nhánh dài $L_2$ vuông góc với gió. Phép xoay $90^\circ$ đổi chỗ hai hướng.
:::

::: exercise exr:gal-beta-series {level=2 kind=computation}
(a) Hãy tìm hiệu chính xác $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$ với $\beta = 0{,}1$ và với $\beta = 10^{-4}$, và so sánh mỗi giá trị với $\beta^2/2$. (b) Máy tính của bạn có thể cho kết quả bằng không với $\beta = 10^{-4}$. Vì sao? (c) Hãy chứng tỏ rằng số hạng tiếp theo của chuỗi là $\tfrac58 \beta^4$, và kiểm tra nó với kết quả cho $\beta = 0{,}1$.
:::

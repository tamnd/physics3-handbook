---
title: Kính phân cực và định luật Malus
source: content/E3-optics/05-polarization/02-pol-polarizers.md
source_hash: "509a2d21"
translator: agent
reviewed_by: ""
---

Hãy cầm kính râm phân cực trước màn hình máy tính xách tay và xoay kính. Ở một góc, màn hình tối đi nhưng không đen hẳn, và màu tối thường hơi lam hoặc tím. Một kính phân cực lí tưởng sẽ làm màn hình đen hẳn. Mục này mô tả tấm phân cực thật bằng hai con số, và cho thấy chúng thay đổi những gì.

## Những tấm phân loại ánh sáng

**Kính phân cực** cho qua phần của $\mathbf{E}$ theo một hướng, gọi là trục của kính, và chặn phần vuông góc với hướng đó. E1 đã chỉ ra cách lưới dây kim loại làm việc này với vi sóng. E1 cũng chỉ ra cách màng nhựa kéo căng nhuộm iốt làm việc đó với ánh sáng (@sec:emw-plane-waves). Màng của Land, làm ra năm 1938, đến nay vẫn có trong kính râm, kính lọc máy ảnh và màn hình [@land1951]. Lưới dây có khoảng cách giữa các dây khoảng \qty{150}{nm} cũng dùng được cho ánh sáng. Một số máy chiếu dùng lưới như vậy, vì lưới không bị phai khi ánh sáng mạnh.

Với kính phân cực lí tưởng, ánh sáng phân cực thẳng có độ rọi năng lượng $I_0$, hợp với trục góc $\theta$, cho
$$ I = I_0\cos^2\theta , $$
đó là **định luật Malus** (@eq:emw-malus). Chỉ phần $E_0\cos\theta$ của trường đi qua, và độ rọi năng lượng tỉ lệ với bình phương của trường. Ánh sáng không phân cực mất một nửa độ rọi năng lượng, vì giá trị trung bình của $\cos^2\theta$ trên mọi góc là $\tfrac12$. Ánh sáng phía sau tấm phân cực thẳng theo trục.

## Tấm phân cực thật

Tấm thật hấp thụ một phần ánh sáng dọc theo trục, và cho qua một phần ánh sáng vuông góc với trục. Hai con số mô tả điều này. $T_1$ là tỉ lệ độ rọi năng lượng đi qua với ánh sáng phân cực thẳng dọc theo trục. $T_2$ là tỉ lệ đó với ánh sáng vuông góc với trục. Với tấm lí tưởng, $T_1 = 1$ và $T_2 = 0$.

Với ánh sáng phân cực thẳng hợp với trục góc $\theta$, phần $\cos^2\theta$ của độ rọi năng lượng nằm dọc theo trục. Phần $\sin^2\theta$ nằm vuông góc với trục (@sec:pol-states). Tấm cho qua tỉ lệ $T_1$ của phần thứ nhất và $T_2$ của phần thứ hai, nên
$$ I = I_0\left(T_1\cos^2\theta + T_2\sin^2\theta\right) . $$ {#eq:pol-malus-real}
Độ rọi năng lượng nhỏ nhất xảy ra ở $\theta = 90^\circ$ và khác không (@fig:pol-real-malus). Tỉ số $T_1/T_2$ là tỉ số dập tắt của tấm. Ánh sáng không phân cực chia đều cho hai hướng, nên tấm thật cho qua tỉ lệ $(T_1 + T_2)/2$ của ánh sáng đó.

Một loại tấm xám thông dụng được bán dưới tên HN38, vì nó cho qua \qty{38}{\%} ánh sáng không phân cực [@hecht2017]. Vậy $T_1 \approx 0{,}76$. Ở đây ta giả sử $T_2 = 0{,}001$ với ánh sáng lục, nên tỉ số dập tắt là 760. Các tấm tốt đạt tỉ số vài nghìn ở vùng lục, nhưng thấp hơn nhiều ở hai đầu quang phổ. Phần ánh sáng lọt qua ở vùng tím là màu bạn thấy qua hai kính râm đặt bắt chéo.

::: figure fig:pol-real-malus {fig=e3-05-real-malus width=0.8}
Định luật Malus cho tấm lí tưởng và cho tấm thật có $T_1 = 0{,}76$ và $T_2 = 0{,}001$, @eq:pol-malus-real, với ánh sáng phân cực thẳng chiếu vào tấm. Đồ thị cho độ rọi năng lượng phía sau tấm, tính theo phần của $I_0$, theo góc $\theta$. Hình nhỏ cho đường cong thật gần $90^\circ$ với thang phóng to 100 lần: đường cong dừng ở $T_2$ và không chạm tới không.
:::

## Hai tấm và ba tấm

Đặt nối tiếp hai tấm thật giống nhau trong ánh sáng không phân cực có độ rọi năng lượng $I_\mathrm{u}$. Phía sau tấm thứ nhất, ánh sáng có độ rọi năng lượng $T_1 I_\mathrm{u}/2$ dọc theo trục và $T_2 I_\mathrm{u}/2$ vuông góc với trục. Nếu tấm thứ hai song song với tấm thứ nhất, mỗi phần đi qua với tỉ lệ riêng, và
$$ I_\parallel = \frac{I_\mathrm{u}}{2}\left(T_1^2 + T_2^2\right) . $$
Nếu tấm thứ hai đặt bắt chéo, hai phần đổi chỗ cho nhau, và $I_\perp = I_\mathrm{u}T_1T_2$. Với các số liệu trên, $I_\parallel = 0{,}289\,I_\mathrm{u}$ và $I_\perp = 0{,}00076\,I_\mathrm{u}$. Cặp tấm có độ tương phản 380, bằng một nửa tỉ số dập tắt của một tấm. Đây là đại lượng mà bài thực hành của chương này đo.

::: example ex:pol-three (Ba tấm thật)
Ánh sáng không phân cực chiếu vào ba tấm (@fig:pol-three-polarizers). Tấm thứ hai hợp với tấm thứ nhất góc $45^\circ$, và tấm thứ ba hợp với tấm thứ nhất góc $90^\circ$. Tỉ lệ nào của $I_\mathrm{u}$ đi qua với các tấm lí tưởng, và với các tấm HN38 có $T_1 = 0{,}76$?

*Ước lượng.* Tấm thứ nhất và tấm thứ ba bắt chéo, nên khi không có tấm giữa, gần như không có gì đi qua. Khi có tấm giữa, mỗi tấm cho qua khoảng một nửa ánh sáng chiếu vào nó, nên khoảng $\tfrac18$ đi qua.

*Lời giải.* Với các tấm lí tưởng, tấm thứ nhất cho qua $\tfrac12 I_\mathrm{u}$. Mỗi tấm còn lại cho qua $\cos^2 45^\circ = \tfrac12$ ánh sáng chiếu vào nó, nên $I = I_\mathrm{u}/8 = 0{,}125\,I_\mathrm{u}$. Với các tấm thật, tạm bỏ qua $T_2$. Khi đó mỗi tấm cho qua $T_1 = 0{,}76$ lần lượng lí tưởng, nên $I = 0{,}76^3\,I_\mathrm{u}/8 = 0{,}055\,I_\mathrm{u}$.

*Kiểm tra.* Đáp số với các tấm thật nhỏ hơn một nửa đáp số lí tưởng, vì ba lần mất \qty{24}{\%} nhân với nhau. Phần nhỏ lọt qua theo hướng vuông góc với trục làm đáp số thay đổi vài phần trăm. @exr:pol-real-sheet-matrix tìm được $0{,}051\,I_\mathrm{u}$ bằng các ma trận ở @sec:pol-jones.
:::

::: figure fig:pol-three-polarizers {fig=e3-05-three-polarizers width=1}
Ba kính phân cực trong ánh sáng không phân cực. (a) Tấm thứ nhất và tấm thứ ba bắt chéo, và gần như không có ánh sáng nào đi qua. (b) Một tấm thứ ba đặt giữa chúng ở góc $45^\circ$ lại cho ánh sáng đi qua. Các vạch ngắn trên mỗi tấm cho biết trục, và các mũi tên cho $\mathbf{E}$ phía sau mỗi tấm. Các con số cho độ rọi năng lượng tính theo phần của $I_\mathrm{u}$, với các tấm lí tưởng.
:::

## Màn hình tinh thể lỏng

Vì sao màn hình máy tính xách tay phát ra ánh sáng phân cực? Mỗi điểm ảnh của màn hình tinh thể lỏng (LCD) thông thường là van ánh sáng giữa hai kính phân cực bắt chéo (@fig:pol-lcd). Giữa hai kính phân cực là lớp tinh thể lỏng dày vài micrômét. Các phân tử dài của lớp này xếp dọc theo những rãnh nhỏ trên mặt kính ở mỗi bên. Hai hệ rãnh vuông góc với nhau. Vì vậy các phân tử xoắn đi $90^\circ$ từ mặt này sang mặt kia của lớp.

Ánh sáng đi qua kính phân cực thứ nhất phân cực thẳng dọc theo các phân tử ở mặt đó. Khi ánh sáng đi qua lớp tinh thể lỏng, hướng phân cực đi theo độ xoắn và quay $90^\circ$. Vì vậy ánh sáng ra khỏi lớp theo trục của kính phân cực thứ hai, và điểm ảnh sáng. Điện áp vài vôn đặt vào lớp làm các phân tử quay dọc theo điện trường, và độ xoắn mất đi. Khi đó kính phân cực thứ hai chặn ánh sáng. Điện áp thấp hơn cho các sắc độ xám. Schadt và Helfrich mô tả ô nematic xoắn này năm 1971 [@schadt1971]. Phần tử cuối cùng của điểm ảnh là kính phân cực, nên ánh sáng tới mắt bạn phân cực thẳng.

::: figure fig:pol-lcd {fig=e3-05-lcd width=1}
Một điểm ảnh của màn hình nematic xoắn, với ánh sáng từ phía sau đi lên theo trang giấy. (a) Không có điện áp: các phân tử xoắn $90^\circ$ qua bề dày của lớp, và sự phân cực của ánh sáng đi theo chúng. Ánh sáng đi qua kính phân cực thứ hai, đặt bắt chéo. (b) Có điện áp: các phân tử quay dọc theo điện trường, và sự phân cực không quay. Kính phân cực thứ hai chặn ánh sáng. Các vạch ngắn trên các kính phân cực cho biết trục của chúng.
:::

::: check chk:pol-polarizers
1. Ánh sáng phân cực thẳng \qty{10}{W/m^2} chiếu vào kính phân cực lí tưởng, hợp với trục góc $60^\circ$. Phần nào đi qua?
2. Một tấm thật có $T_1 = 0{,}80$ và $T_2 = 0{,}002$. Tìm tỉ số dập tắt của tấm, và tỉ lệ ánh sáng không phân cực mà tấm cho qua.
3. Hai tấm như ở câu 2 đặt bắt chéo. Bao nhiêu phần ánh sáng không phân cực đi qua?
4. Vì sao ánh sáng từ điểm ảnh LCD luôn phân cực thẳng, dù điện áp trên điểm ảnh là bao nhiêu?
:::

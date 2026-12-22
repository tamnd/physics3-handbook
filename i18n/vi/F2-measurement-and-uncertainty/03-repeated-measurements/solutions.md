---
title: Lời giải
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/solutions.md
source_hash: "f85e4e1e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rep-ready
1. $\qty{0.01}{s}/\sqrt{12} = \qty{0.0029}{s}$.
2. $(1 - 2) + (3 - 2) + (2 - 2) + (4 - 2) = 2$.
3. Đạo hàm $-2(3 - c) - 2(5 - c)$ bằng không tại $c = 4$, giá trị trung bình của 3 và 5.
4. $\sigma_1^2 + \sigma_2^2$; với nửa tổng, $(\sigma^2 + \sigma^2)/4 = \sigma^2/2$.
5. $\nu \approx \tfrac12 (0{,}25)^{-2} = 8$.
:::

::: answer chk:rep-s
1. Giá trị trung bình là 6, các bình phương độ lệch có tổng bằng 8, nên $s = \sqrt{8/2} = 2$ khi chia cho $n - 1$, và $\sqrt{8/3} = 1{,}63$ khi chia cho $n$.
2. Nó vẫn ở gần cùng một giá trị, khoảng 0,07 s; chỉ độ tản của chính nó co lại.
3. $1/\sqrt{2(n - 1)} = 0{,}1$ cho $n - 1 = 50$, nên cần khoảng 51 số đọc.
:::

::: answer chk:rep-standard-error
1. $0{,}30/\sqrt{25} = 0{,}060$ mm.
2. $\sqrt{n} = 3$, nên cần 9 số đọc.
3. $\sqrt{1 + 99 \times 0{,}1} = \sqrt{10{,}9} = 3{,}3$.
:::

::: answer chk:rep-cavendish
1. $0{,}2928/\sqrt{6} = 0{,}120$.
2. Giá trị trung bình của 28 giá trị còn lại là 5,4336, nên giá trị trung bình giảm 0,014.
:::

## Độ tản và giá trị trung bình

::: answer exr:rep-predict-check
(a) Không. (b) $\sqrt{10} = 3{,}2$. (c) Độ phân giải, một độ trôi, các số đọc tương quan, và các sai số mà mọi số đọc cùng chịu. (d) Mười dao động một lần.
:::

::: solution exr:rep-predict-check
(a) Độ tản của các lần bấm giờ đơn lẻ là một tính chất của ngón tay cái và của dao động; với một trăm lần bấm giờ, $s$ ổn định gần $\sigma$ (@sec:rep-standard-deviation). (b) Theo @eq:rep-standard-error, giá trị trung bình tốt lên $\sqrt{100/10} = 3{,}2$ lần. (c) Một bước hiển thị lớn hơn độ tản, một độ trôi của tâm, các tương quan giữa các số đọc, và mọi sai số mà mọi số đọc cùng chịu (@sec:rep-standard-error). (d) Một lần bấm giờ mười dao động chỉ có một phần mười sai số cú bấm. Như vậy nó tốt hơn $\sqrt{10}$ lần so với giá trị trung bình của mười lần bấm giờ đơn lẻ, trong các điều kiện của @ex:rep-ten-swings.
:::

::: answer exr:rep-desk
(a) Điều kiện tái lập. (b) 602,4 mm, 601,5 mm, 4,3 mm, 1,2 mm. (c) 601,6 mm, 601,5 mm, 1,9 mm, 0,54 mm.
:::

::: solution exr:rep-desk
(a) Mười hai người đo đọc thước, nên người đo đã thay đổi: đây là các điều kiện tái lập, dù chỉ có một thước và một bàn. (b) Tổng là 7229 mm, nên $\bar{q} = 602{,}42$ mm. Khi sắp xếp, hai số đọc ở giữa là 601 mm và 602 mm, nên trung vị là 601,5 mm. Các bình phương độ lệch có tổng 198,9 mm², nên $s = \sqrt{198{,}9/11}\ \mathrm{mm} = 4{,}25$ mm và $s(\bar{q}) = 4{,}25/\sqrt{12}\ \mathrm{mm} = 1{,}23$ mm. (c) Với 605 mm, $\bar{q} = 601{,}58$ mm, trung vị vẫn là 601,5 mm, $s = 1{,}88$ mm và $s(\bar{q}) = 0{,}54$ mm. Chính việc tìm ra nguyên nhân của sơ suất, chứ không phải việc bỏ số đọc đi, đã sửa được kết quả.
:::

::: answer exr:rep-weights
(c) Phương sai $\sigma^2 (1/n + \sum_k d_k^2)$ nhỏ nhất khi mọi $d_k = 0$. (d) Giả thiết về một phương sai chung $\sigma^2$.
:::

::: solution exr:rep-weights
(a) Các sai số độc lập, nên phương sai của $\sum_k w_k q_k$ là $\sum_k w_k^2 \sigma^2$. (b) $\sum_k (1/n + d_k)^2 = n/n^2 + (2/n)\sum_k d_k + \sum_k d_k^2 = 1/n + \sum_k d_k^2$, vì các $d_k$ có tổng bằng không. (c) Tổng bình phương $\sum_k d_k^2$ không bao giờ âm, và chỉ bằng không khi mọi $d_k = 0$, tức là với giá trị trung bình. (d) Giả thiết về một phương sai chung không còn đúng. Một số đọc chính xác hơn đáng được một trọng số lớn hơn; Chương 8 chỉ ra rằng các trọng số $1/u_k^2$ cho phương sai nhỏ nhất.
:::

## Độ lệch chuẩn và sai số chuẩn

::: answer exr:rep-two-readings
(b) $s = 0{,}014$ s, $s(\bar{q}) = 0{,}010$ s, được biết đến khoảng 70 phần trăm.
:::

::: solution exr:rep-two-readings
(a) Giá trị trung bình là $(q_1 + q_2)/2$, và các độ lệch là $\pm(q_1 - q_2)/2$. Bình phương của chúng có tổng $(q_1 - q_2)^2/2$, và với $n - 1 = 1$, $s = |q_1 - q_2|/\sqrt{2}$. Khi đó $s(\bar{q}) = s/\sqrt{2} = |q_1 - q_2|/2$. (b) $s = 0{,}02/\sqrt{2} = 0{,}014$ s và $s(\bar{q}) = 0{,}010$ s. Với $\nu = 1$, $s$ bất định khoảng $1/\sqrt{2} = 71$ phần trăm. (c) Hai số đọc có thể phù hợp với nhau một cách ngẫu nhiên: hai số đọc này cách nhau 0,02 s, trong khi độ tản trong bài thực hành là 0,07 s. Một kết quả từ chúng sẽ khẳng định một độ chính xác tốt quá năm lần.
:::

::: answer exr:rep-correlated
(b) $\rho\sigma^2$. (c) $n \geq 91$. (d) Không: $\rho \geq -1/(n - 1)$.
:::

::: solution exr:rep-correlated
(a) Trong @eq:rep-var-mean-general có $n$ số hạng $\sigma^2$ và $n(n - 1)$ số hạng $\rho\sigma^2$, nên $\sigma^2(\bar{q}) = [n\sigma^2 + n(n - 1)\rho\sigma^2]/n^2 = (\sigma^2/n)[1 + (n - 1)\rho]$. (b) Khi $n \to \infty$, biểu thức trong ngoặc chia cho $n$ tiến tới $\rho$, nên $\sigma^2(\bar{q}) \to \rho\sigma^2$. (c) Tỉ số của $\sigma^2(\bar{q})$ với giới hạn của nó là $1 + (1 - \rho)/(n\rho)$. Để $\sigma(\bar{q})$ nằm trong khoảng 10 phần trăm, tỉ số này phải không quá $1{,}1^2 = 1{,}21$, nên $n \geq 0{,}95/(0{,}05 \times 0{,}21) = 90{,}5$, tức là $n \geq 91$. (d) Phương sai của giá trị trung bình không thể âm, nên $1 + (n - 1)\rho \geq 0$, hay $\rho \geq -1/(n - 1)$.
:::

::: answer exr:rep-program
(b) Định luật không còn đúng ở gần $n = 34$. (c) Độ tản tiến tới $3/\sqrt{n}$.
:::

::: solution exr:rep-program
(a) Các điểm nằm trên một đường thẳng có hệ số góc $-1/2$, trong phạm vi độ tản của 2000 giá trị trung bình. (b) Giá trị trung bình của $n$ số đọc có sai số do độ trôi $0{,}01(n + 1)/2 \approx 0{,}005n$ so với giá trị lúc bắt đầu. Nó bằng phần ngẫu nhiên $1/\sqrt{n}$ khi $n^{3/2} = 200$, ở gần $n = 34$; sau đó sai số tăng lên. (c) Các sai số này có phương sai $0{,}36/(1 - 0{,}64) = 1$ và tương quan $0{,}8^m$ giữa các số đọc cách nhau $m$. Với $n$ lớn, phương sai của giá trị trung bình tiến tới $(1/n)(1 + 0{,}8)/(1 - 0{,}8) = 9/n$, nên độ tản tiến tới $3/\sqrt{n}$. Với $n$ nhỏ, nó nằm giữa $1/\sqrt{n}$ và $3/\sqrt{n}$.
:::

::: answer exr:rep-resolution-floor
(a) Cả hai đều bằng không. (b) Khoảng 0,29 g, cộng với thành phần hiệu chuẩn của cân. (c) Có, với các điều kiện.
:::

::: solution exr:rep-resolution-floor
(a) Mọi số đọc đều là 8 g, nên $s = 0$ và $s/\sqrt{10} = 0$. (b) Số không chỉ cho biết độ tản nhỏ hơn bước hiển thị. Độ phân giải để lại hình chữ nhật có nửa độ rộng 0,5 g, nên $u = 0{,}5/\sqrt{3} = 0{,}29$ g (@sec:ins-rectangular), và sự hiệu chuẩn của cân thêm thành phần riêng của nó. (c) Khối lượng của các vật khác nhau, nên hai số đọc được làm tròn từ những chỗ khác nhau trong một bước, và hiệu của chúng là 7 g, 8 g hoặc 9 g. Nếu khối lượng của các vật trải trên vài gam, hai sai số làm tròn của mỗi hiệu gần như độc lập và có dạng chữ nhật. Khi đó mỗi hiệu có $u = \sqrt{2} \times 0{,}29 = 0{,}41$ g, và giá trị trung bình của $n$ hiệu có $0{,}41/\sqrt{n}$ g. Giá trị đó tốt hơn 0,29 g khi $n \geq 3$. Điều này cần một cái cân tuyến tính, một số không không trôi giữa hai số đọc, và các vật có khối lượng không liên quan đến các bước.
:::

## Đánh giá loại A

::: answer exr:rep-spring-runs
(a) 0,44 ms, so với 0,41 ms. (c) 0,81113(14) s, $\nu = 9$.
:::

::: solution exr:rep-spring-runs
(a) Giá trị trung bình là 0,811130 s và $s(q_k) = 0{,}439$ ms. Với $\nu = 9$, $s$ được biết đến khoảng 24 phần trăm, nên nó phù hợp với giá trị loại B 0,41 ms. (b) Mô hình loại B của Chương 2 đã dự đoán đúng độ tản mà các lần lặp lại cho thấy, như lẽ ra phải thế. (c) $s(\bar{q}) = 0{,}439/\sqrt{10} = 0{,}139$ ms, nên chu kì là 0,81113(14) s với $\nu = 9$.
:::

::: answer exr:rep-cavendish-order
(a) 5,496(50) và 5,472(63). (b) Không: bằng 0,3 lần độ bất định của nó.
:::

::: solution exr:rep-cavendish-order
(a) 11 giá trị đầu của sợi dây thứ hai có giá trị trung bình 5,4964 với $s = 0{,}1643$ và $s(\bar{q}) = 0{,}0495$. 12 giá trị cuối có 5,4717 với $s = 0{,}2183$ và $s(\bar{q}) = 0{,}0630$. (b) Hiệu là 0,0247, với độ bất định chuẩn $\sqrt{0{,}04954^2 + 0{,}06302^2} = 0{,}0802$; tỉ số là 0,31. (c) Một hiệu bằng vài độ bất định chuẩn sẽ gợi ý một độ trôi; khi đó $s/\sqrt{23}$ sẽ không phải là độ bất định của giá trị trung bình.
:::

::: answer exr:rep-lab-bias
(a) $b = 0{,}022$ s, $u(b) = 0{,}014$ s. (b) Từ $-0{,}007$ s đến $0{,}050$ s. (c) $b = 0{,}001$ s, $u(b) = 0{,}016$ s, từ $-0{,}031$ s đến $0{,}034$ s; hai phép kiểm tra chỉ khác nhau theo hệ số 1,14.
:::

::: solution exr:rep-lab-bias
(a) Một sai số chung $b$ trong mọi lần bấm giờ mười dao động thêm $b/10$ vào chu kì, nên $b = 10 \times (1{,}79735 - 1{,}7952)$ s $= 0{,}0215$ s, với $u(b) = 10 \times \sqrt{0{,}00141^2 + 0{,}0002^2}$ s $= 0{,}0143$ s. (b) $0{,}0215 \pm 0{,}0286$ s, từ $-0{,}007$ s đến $0{,}050$ s. (c) Với các lần bấm giờ một dao động, $b = 1{,}7965 - 1{,}7952 = 0{,}0013$ s với $u(b) = \sqrt{0{,}0163^2 + 0{,}0002^2} = 0{,}0163$ s, nên $b$ nằm từ $-0{,}031$ s đến $0{,}034$ s. Hai phép kiểm tra $b$ khác nhau theo hệ số $0{,}0163/0{,}0143 = 1{,}14$. Cả hai tập có độ tản cú bấm gần như nhau, và $b$ là một sai số của mỗi lần bấm giờ, nên cả hai tìm ra nó tốt gần như nhau. Phép chia cho 10 làm chu kì chính xác hơn 11 lần, nhưng nó cũng chia ảnh hưởng của $b$ cho 10.
:::

::: hint exr:rep-program
Hãy dùng một bộ sinh số ngẫu nhiên có hạt giống cố định, để có thể chạy lại đúng như cũ. Ở (b), hãy cộng $0{,}01k$ vào số đọc thứ $k$ và đo sai số của mỗi giá trị trung bình so với 0, giá trị lúc bắt đầu. Ở (c), hãy bắt đầu mỗi lần chạy với $e_1$ có phân bố chuẩn tắc và tạo các sai số sau theo quy tắc đã cho.
:::

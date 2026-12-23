---
title: "Thực hành: số đếm và nhiễu"
source: content/F2-measurement-and-uncertainty/04-distributions/07-dis-counting-lab.md
source_hash: "268e70c0"
translator: agent
reviewed_by: ""
---

Bài thực hành này tạo ra cả hai biểu đồ tần số của @fig:dis-opening từ chính các số đọc của bạn. Phần thứ nhất ghi nhiễu của gia tốc kế của điện thoại và hỏi nó có theo phân bố Gauss không. Phần thứ hai đếm các sự kiện hiếm và hỏi chúng có tuân theo định luật Poisson không, với phương sai bằng giá trị trung bình. Riêng chiếc điện thoại đã làm được cả hai phần; một ống đếm Geiger rẻ tiền thêm một cách thứ hai để có các số đếm (@fig:dis-lab-setup).

::: figure fig:dis-lab-setup {fig=f2-04-lab-setup width=1}
Bố trí của bài thực hành. (a) Một chiếc điện thoại nằm phẳng trên một chiếc khăn gấp đặt trên bàn, đang ghi gia tốc kế của nó. (b) Cách thứ hai của phần hai: một ống đếm Geiger đặt trên một lọ muối thay thế đậy kín, và cũng ống đếm đó ở phía xa của căn phòng để đo phông.
:::

::: lab lab:dis-counting (Số đếm và nhiễu) {kind=home kit=phone}
*Mục tiêu.* Ghi 10 000 số đọc của gia tốc kế của điện thoại khi nằm yên và so sánh biểu đồ tần số của chúng với một phân bố Gauss. Sau đó đếm các sự kiện hiếm trong nhiều khoảng thời gian bằng nhau, và kiểm tra xem phương sai của chúng có bằng giá trị trung bình không.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng ghi gia tốc kế kèm dấu thời gian, như phyphox [@staacks2018]. Một chiếc khăn gấp. Một máy tính có bảng tính hoặc một chương trình ngắn. Cho cách thứ hai của phần hai: một bộ ống đếm Geiger kêu tách hoặc ghi lại số đếm, và một lọ muối thay thế đậy kín, phần lớn là kali clorua.

*Các bước.*

1. Đặt điện thoại nằm phẳng trên khăn, xa cửa ra vào và máy móc. Ghi gia tốc ở 100 Hz trong ít nhất 110 s, và không chạm vào bàn.
2. Bỏ 5 s đầu và 5 s cuối của bản ghi, và giữ 10 000 số đọc của trục thẳng đứng.
3. Tìm giá trị trung bình và $s$. Vẽ các số đọc theo thứ tự, rồi dưới dạng một biểu đồ tần số với các khoảng rộng $s/5$, dưới dạng mật độ theo @eq:dis-density-estimate, cùng với phân bố Gauss có cùng giá trị trung bình và $s$.
4. Đếm các số đọc nằm ngoài $\pm s$, $\pm 2s$ và $\pm 3s$ và so sánh với @eq:dis-gaussian-fractions.
5. Phần hai, cách dùng điện thoại: chia 10 000 số đọc thành 100 khối, mỗi khối 100 số đọc. Trong mỗi khối, đếm các số đọc cao hơn giá trị trung bình quá $2s$. Các số đếm này là các sự kiện hiếm của bạn.
6. Phần hai, cách dùng ống đếm: đếm các tiếng tách trong 60 khoảng thời gian 10 s khi ống đếm ở xa lọ, rồi trong 60 khoảng thời gian 10 s khi ống đếm đặt trên lọ.
7. Với mỗi tập số đếm, tìm giá trị trung bình, phương sai thực nghiệm và tỉ số của chúng. Vẽ biểu đồ tần số cùng với các xác suất Poisson có cùng giá trị trung bình. Với ống đếm, tìm tốc độ ròng từ muối theo @eq:dis-net-rate.

::: safety
Một bộ ống đếm Geiger có điện áp cao trong mạch của ống: hãy giữ vỏ của nó đóng kín và cho nó chạy bằng pin. Muối thay thế là một sản phẩm thực phẩm, và độ phóng xạ của nó thấp; hãy giữ lọ đậy kín và để xa trẻ nhỏ.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Các số đọc gia tốc kế là 10 000 số đọc của @fig:dis-opening: tâm 9,806 m/s² với nhiễu theo phân bố chuẩn 0,0127 m/s². Đó là nhiễu 1,3 mg ở 100 Hz trong bảng dữ liệu của cảm biến BMI160 [@bosch2020bmi160]. Các số đếm của ống đếm được rút từ các phân bố Poisson với giá trị trung bình 5,0 mỗi khoảng thời gian khi ở xa lọ và 18,0 khi ở trên lọ.

10 000 số đọc có giá trị trung bình 9,80582 m/s² và $s = 0{,}01275$ m/s². Các tỉ lệ nằm trong $\pm s$, $\pm 2s$ và $\pm 3s$ là 68,2, 95,6 và 99,68 phần trăm, so với 68,3, 95,4 và 99,73 của một phân bố Gauss (@sec:dis-gaussian). Biểu đồ tần số bám theo hình chuông trong @fig:dis-lab-results (a). Với một chiếc điện thoại thật, hãy tìm những gì mô phỏng bỏ qua. Đó có thể là một độ trôi chậm của giá trị trung bình khi cảm biến ấm lên, hay các bước của bộ chuyển đổi, mà @exr:dis-steps sẽ xét.

Các số đếm cho bảng dưới đây. Trong mỗi khối 100 số đọc, một số đọc cao hơn giá trị trung bình quá $2s$ với xác suất 0,023 đối với một phân bố Gauss. Các sự kiện hiếm này gần với phân bố Poisson, với phương sai nhỏ hơn giá trị trung bình một chút: bằng $1 - 0{,}023 = 0{,}977$ lần giá trị trung bình, vì mỗi khối chỉ có 100 cơ hội.

| Số đếm | Số khoảng | Giá trị trung bình | Phương sai | Phương sai/giá trị trung bình | $u$ của tỉ số |
| --- | --- | --- | --- | --- | --- |
| Số đọc ngoài $+2s$, khối 100 số đọc | 100 | 2,10 | 1,83 | 0,87 | 0,14 |
| Tiếng tách trong 10 s, xa lọ | 60 | 4,32 | 4,32 | 1,00 | 0,18 |
| Tiếng tách trong 10 s, trên lọ | 60 | 17,68 | 22,59 | 1,28 | 0,18 |

$u$ của tỉ số là $\sqrt{2/(N - 1)}$ với $N$ khoảng, tức độ tản mà một số đếm Poisson sẽ cho. Cả ba tỉ số đều nằm trong phạm vi 1,6 độ bất định như thế quanh 1, nên ba tập số đếm phù hợp với định luật Poisson. Các biểu đồ tần số trong @fig:dis-lab-results (b) và (c) cho thấy các hình dạng: gần giá trị trung bình 2, các số đếm nghiêng về bên phải, và gần 18 chúng là một hình chuông.

::: figure fig:dis-lab-results {fig=f2-04-lab-results width=1}
Các số đọc mô phỏng của bài thực hành. (a) Biểu đồ tần số của 10 000 số đọc gia tốc kế dưới dạng mật độ, với các khoảng rộng 0,0025 m/s², cùng phân bố Gauss có cùng giá trị trung bình và $s$. (b) Số đếm các số đọc ngoài $+2s$ trong 100 khối 100 số đọc, dưới dạng tỉ lệ các khối có mỗi số đếm, với các xác suất Poisson của giá trị trung bình 2,10 dưới dạng các chấm. (c) Số đếm các tiếng tách trong 60 khoảng thời gian 10 s trên lọ, dưới dạng tỉ lệ, với các xác suất Poisson của giá trị trung bình 17,68 dưới dạng các chấm.
:::

Tốc độ ròng từ muối là
$$ R = \frac{1061 - 259}{\qty{600}{s}} = \qty{1.337}{s^{-1}} , \qquad u(R) = \frac{\sqrt{1061 + 259}}{\qty{600}{s}} = \qty{0.061}{s^{-1}} , $$
theo @eq:dis-net-rate với các thời gian bằng nhau, nên $R = \qty{1.34(6)}{s^{-1}}$. Phông, 0,43 số đếm mỗi giây hay 26 số đếm mỗi phút, là phông thông thường của một ống đếm nhỏ. Nó cũng gần với tốc độ mà Rutherford và Geiger đã đếm các chớp sáng của họ (@sec:dis-rutherford).

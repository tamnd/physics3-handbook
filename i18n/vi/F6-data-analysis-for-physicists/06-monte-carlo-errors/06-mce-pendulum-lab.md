---
title: "Thực hành: chu kì từ một chiếc điện thoại"
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/06-mce-pendulum-lab.md
source_hash: "67e7c919"
translator: agent:m1ch08
reviewed_by: ""
---

Một chiếc điện thoại có một con quay hồi chuyển đo tốc độ quay của nó một trăm lần mỗi giây hoặc hơn. Treo điện thoại thành một con lắc, và con quay hồi chuyển ghi lại mọi dao động. Ba phút cho hơn một trăm chu kì, mỗi chu kì được bấm giờ chính xác tới vài mili giây. Sai số của trung bình của chúng là bao nhiêu? Bootstrap và các khối của chương này đều trả lời, và cả hai câu trả lời đều sai, vì một lí do mà sự tự tương quan làm lộ ra.

::: lab lab:mce-pendulum (Chu kì từ một chiếc điện thoại) {kind=home kit=phone}
*Mục tiêu.* Ghi lại khoảng một trăm dao động của một chiếc điện thoại treo thành con lắc. Tìm chu kì trung bình và sai số của nó theo ba cách: bằng bootstrap, bằng các khối, và từ lần cắt đầu tiên và lần cắt cuối cùng. Tìm $g$ từ chu kì và chiều dài.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng miễn phí phyphox và thí nghiệm "Gyroscope (Rotation Rate)" của nó trong nhóm "Raw Sensors" [@phyphox-gyroscope; @staacks2018]. Một túi zip chắc chắn vừa đựng điện thoại. Hai đoạn dây mảnh, mỗi đoạn dài khoảng 1 m. Một cán chổi gác ngang qua lưng hai chiếc ghế. Một thước dây. Một chiếc đệm hoặc một chiếc giường bên dưới chỗ dao động. Một máy tính có Go, hoặc một bảng tính.

*Các bước.*

1. Gia cố hai góc trên của túi bằng băng dính, ở cả hai mặt. Cho điện thoại vào túi, dựng đứng, rồi đóng túi lại. Buộc một sợi dây qua mỗi góc đã dán, phía trên điện thoại, hoặc buộc mỗi sợi dây vòng quanh túi, ngay dưới mép khóa.
2. Buộc các đầu dây còn lại vào cán chổi, cách nhau khoảng 30 cm. Nhìn từ bên cạnh, hai sợi dây tạo thành một đường thẳng, nên điện thoại đung đưa tới lui bên dưới cán chổi mà không xoắn. Xoay túi sao cho màn hình hướng dọc theo phương dao động. Khi đó điện thoại quay quanh trục $x$ của nó, trục chạy ngang màn hình.
3. Đo chiều dài $L$ từ mặt trên của cán chổi tới giữa điện thoại, theo phương thẳng đứng. Nhắm tới khoảng 0,80 m, và đọc nó chính xác tới 2 mm.
4. Bắt đầu thí nghiệm. Với một túi mỏng, bạn có thể chạm vào nút bắt đầu qua lớp nhựa. Hoặc, trước bước 1, hãy đặt một lần chạy hẹn giờ trong phyphox, bắt đầu sau một khoảng trễ đủ dài cho các bước 1 đến 3. Kéo túi sang một bên khoảng 12 cm, về phía màn hình, rồi thả ra mà không đẩy. Đó là một góc khoảng 0,15 rad.
5. Ghi trong 200 s, khoảng 110 dao động. Dừng thí nghiệm và xuất dữ liệu thành một tệp CSV. Cắt bỏ các số đo trước lúc thả tay và dao động đầu tiên sau đó, vì tay bạn làm nhiễu chúng.
6. Trừ đi trung bình của các số đo $x$. Tìm mỗi thời điểm mà các số đo cắt lên qua số không. Hãy nội suy nó trên đường thẳng nối hai số đo ở hai bên, dùng nhãn thời gian của chúng. Khoảng cách giữa hai số đo, 10 ms hoặc ít hơn, dài hơn nhiều so với sai số của một lần cắt, khoảng 1 ms. Bỏ qua một lần cắt đến chưa tới nửa chu kì sau lần cắt trước. Hiệu của các lần cắt liên tiếp là các chu kì.
7. Tìm trung bình và độ lệch chuẩn $s$ của $N$ chu kì, và hệ số tương quan $\hat\rho(1)$ của các chu kì kề nhau. Tìm sai số của trung bình bằng bootstrap và từ các khối gồm $b = 1$ tới 32 chu kì.
8. Tìm biên độ $A$ của mỗi dao động, bằng số đo lớn nhất của nó nhân với chu kì rồi chia cho $2\pi$.

::: safety
Dán băng dính vào các góc của túi, vì một sợi dây xuyên qua lớp nhựa trần có thể làm rách túi và làm rơi điện thoại. Buộc các nút thật chắc và thử chúng trước với một túi có cùng khối lượng. Giữ dao động nhỏ và thấp phía trên một chiếc đệm hoặc một chiếc giường, và giữ mặt tránh xa đường đi của nó.
:::
:::

## Vì sao các chu kì kéo ngược nhau

Mỗi chu kì là hiệu của hai thời điểm cắt, $T_i = t_i - t_{i-1}$. Nhiễu của con quay hồi chuyển dời mỗi lần cắt đi một khoảng thời gian ngẫu nhiên nhỏ. Các khoảng thời gian này có độ lớn gần bằng nhau, $\sigma_t$, ở mỗi lần cắt, và chúng độc lập từ lần này sang lần sau. Một lần cắt đến muộn làm một chu kì dài ra và chu kì sau ngắn lại. Vậy mỗi chu kì có phương sai $2\sigma_t^2$, và các chu kì kề nhau có hiệp phương sai $-\sigma_t^2$ (@exr:mce-lab-ends). Hệ số tương quan của chúng là $\rho(1) = -1/2$, và nó bằng không ở các độ trễ lớn hơn. Khi đó thời gian tự tương quan tích phân của @eq:mce-tauint bằng $\tfrac12 - \tfrac12 = 0$.

Tổng của các chu kì cho thấy điều đó có nghĩa là gì. Các số hạng của nó triệt tiêu từng cặp, và $\sum_i T_i = t_N - t_0$. Vậy chu kì trung bình là $(t_N - t_0)/N$, và chỉ lần cắt đầu tiên và lần cắt cuối cùng mang nhiễu. Sai số của nó là $\sqrt2\,\sigma_t/N = s/N$, vì $s = \sqrt2\,\sigma_t$. Nó giảm theo $1/N$, chứ không theo $1/\sqrt N$.

*Số đo mô phỏng.* Các con số và các hình của bài thực hành này lấy từ số đo mô phỏng, không phải phép đo thật. Mô phỏng `bootstrap` cho một chất điểm dao động ở $L = 0.800$ m với $g = 9.81$ m/s$^2$. Biên độ bắt đầu ở 0,15 rad và tắt dần với thời gian đặc trưng 400 s. Một dao động có biên độ $A$ kéo dài $1 + A^2/16$ lần chu kì của các dao động nhỏ [@nelson1986]. Con quay hồi chuyển cho 100 số đo mỗi giây, với nhiễu 0,002 rad/s và độ lệch 0,003 rad/s. Tại một lần cắt, các số đo thay đổi với độ dốc $A\omega_0^2$, trong đó $\omega_0 = 2\pi/T$. Nhiễu chia cho độ dốc ấy cho $\sigma_t = 1.1$ ms lúc đầu và 1,8 ms lúc cuối, và nhỏ đi một chút sau phép nội suy. Vậy $\sigma_t$ tăng dần khi dao động tắt, và bài thực hành này coi nó là không đổi. Bản ghi của chính bạn nên thay chỗ cho chúng.

::: figure fig:mce-lab-trace {fig=f6-06-lab-trace width=1}
(a) Cách bố trí, nhìn từ bên cạnh: điện thoại trong túi treo trên hai sợi dây từ một cán chổi và dao động quanh cán chổi. Trục $x$ của nó hướng dọc theo cán chổi. (b) Các số đo của con quay hồi chuyển quanh trục $x$ trong 6 s đầu tiên, số đo mô phỏng, không phải phép đo thật. Các vòng tròn rỗng đánh dấu các lần cắt lên qua giá trị trung bình ở 1,062 s, 2,857 s và 4,654 s. Nhiễu 0,002 rad/s quá nhỏ để thấy được ở thang này.
:::

## Sai số của chu kì trung bình

Hàm `Crossings` làm bước 6, và `Diffs` biến các lần cắt thành các chu kì:

```go file=examples/F6/mcerr/jackknife.go region=crossings
// Crossings returns the times at which the readings w, taken at the times ts, cross their mean upward. It first
// subtracts the mean of w, which removes a constant offset of the sensor. Each crossing time is interpolated on the
// straight line between the two readings on either side. A crossing less than gap after the one before is noise,
// and is skipped.
func Crossings(ts, w []float64, gap float64) []float64 {
    m := Mean(w)
    var c []float64
    for i := 1; i < len(w); i++ {
        a, b := w[i-1]-m, w[i]-m
        if a < 0 && b >= 0 {
            t := ts[i-1] + (ts[i]-ts[i-1])*(-a)/(b-a)
            if len(c) == 0 || t-c[len(c)-1] > gap {
                c = append(c, t)
            }
        }
    }
    return c
}
```

Có 111 lần cắt, cho $N = 110$ chu kì, với trung bình 1,795879 s và $s = 1.85$ ms. Các chu kì kề nhau có $\hat\rho(1) = -0.48$, gần với $-1/2$. @fig:mce-lab-trace cho thấy các dao động đầu tiên và @fig:mce-lab-periods cho thấy các chu kì. Bảng so sánh các sai số của trung bình.

| Phương pháp | Sai số của chu kì trung bình (ms) |
| --- | --- |
| $s/\sqrt N$, sai số ngây thơ | 0,176 |
| bootstrap của 110 chu kì, $B = 10\,000$ | 0,177 |
| các khối 3 chu kì | 0,112 |
| các khối 27 chu kì | 0,256 |
| lần cắt đầu tiên và lần cắt cuối cùng, $s/N$ | 0,0168 |
| độ tản mát của các trung bình của 400 lần chạy mô phỏng | 0,0167 |

Bootstrap cho sai số ngây thơ, như nó phải cho với các số đo mà nó coi là độc lập. Sai số từ các khối lúc đầu giảm, ngược với đoạn leo lên của một chuỗi. Các khối gồm vài chu kì có chung đầu mút với nhau, và điều đó loại bỏ phần lớn nhiễu của các lần cắt bên trong chúng. Quá 8 chu kì, sai số lại leo lên, vì bản thân chu kì trôi dần. Khi dao động tắt dần, chu kì của nó ngắn lại: 20 chu kì đầu có trung bình 1,79660 s và 20 chu kì cuối có trung bình 1,79541 s. Các khối dài coi độ trôi 1,2 ms ấy là độ tản mát. Không độ dài khối nào cho đúng sai số. Lần cắt đầu tiên và lần cắt cuối cùng cho nó, 0,0168 ms, chỉ khoảng một phần mười sai số ngây thơ. Mô phỏng có thể lặp lại lần chạy 400 lần, và độ tản mát của 400 trung bình là 0,0167 ms.

::: figure fig:mce-lab-periods {fig=f6-06-lab-periods width=1}
(a) Cả 110 chu kì theo số thứ tự của dao động, số đo mô phỏng, không phải phép đo thật. Đường liền là chu kì của mô hình, ngắn đi 1,6 ms khi biên độ giảm từ 0,150 rad xuống 0,093 rad. (b) Sai số của chu kì trung bình từ các khối $b$ chu kì. Đường nét đứt là sai số ngây thơ 0,176 ms, cũng là giá trị mà bootstrap cho. Đường chấm chấm là sai số từ lần cắt đầu tiên và lần cắt cuối cùng, 0,0168 ms.
:::

## Từ chu kì tới $g$

Công thức đơn giản $4\pi^2 L/T^2$ với chu kì trung bình cho 9,7925 m/s$^2$, thấp hơn giá trị 9,81 của mô phỏng 0,18 phần trăm. Biên độ giải thích điều đó. Các biên độ giảm từ 0,150 rad xuống 0,093 rad, và trung bình của $A^2$ trên 110 dao động là 0,01442. Vậy chu kì trung bình dài hơn chu kì của các dao động nhỏ theo thừa số $1 + 0.01442/16 = 1.00090$. Khi đó chu kì của các dao động nhỏ là 1,79426 s, so với 1,79428 s trong mô phỏng. Từ đó $g = 9.8102$ m/s$^2$.

Chiều dài quyết định sai số của $g$. Sai số 2 mm trên 0,800 m là 0,25 phần trăm của $L$, và do đó của $g$: 0,025 m/s$^2$. Sai số của chu kì thêm vào đó 0,0019 phần trăm. Kết quả là $g = 9.810 \pm 0.025$ m/s$^2$, và phần của con quay hồi chuyển trong sai số nhỏ tới mức không thấy được. Một chiếc điện thoại thật cần thêm một hiệu chỉnh nữa. Nó không phải là một chất điểm, và một vật cao $h$ treo cứng ở $L$ dao động như thể $L^2$ là $L^2 + h^2/12$ [@nelson1986]. Với một chiếc điện thoại dài 16 cm ở 0,80 m, điều đó nâng $g$ lên 0,33 phần trăm, nhiều hơn sai số của $L$. Một chiếc điện thoại lắc lư trên dây thì khó mô hình hóa hơn, và nó giới hạn độ chính xác của $g$ ở cỡ vài phần nghìn.

*Ghi chép của bạn.* Báo cáo chu kì trung bình với sai số từ hai đầu, và nói vì sao bootstrap không phải là sai số ở đây. Vẽ sai số từ các khối theo $b$, và các chu kì theo số thứ tự của dao động. Nếu một chu kì lệch hẳn ra khoảng nửa chu kì, chương trình đã tìm thấy một lần cắt giả hoặc bỏ sót một lần cắt. Hãy tăng khoảng cách tối thiểu, hoặc bắt đầu với một dao động lớn hơn. Nếu $\hat\rho(1)$ cách xa $-1/2$, hãy tìm một độ trôi của các chu kì hoặc một sự xoắn của điện thoại. Tìm $g$, và liệt kê các hiệu chỉnh theo thứ tự độ lớn của chúng.

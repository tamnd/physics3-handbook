---
title: "Thực hành: một điện thoại rơi tự do"
source: content/F5-computational-physics/01-go-for-physicists/07-gop-drop-lab.md
source_hash: "afaff95f"
translator: agent
reviewed_by: ""
---

Các phép kiểm thử của chương này kiểm tra mã với chuyển động rơi chính xác. Bài thực hành này kiểm tra chuyển động rơi chính xác với một lần rơi thật, dùng điện thoại làm đồng hồ. Gia tốc kế của điện thoại đo lực đẩy mà vỏ máy tác dụng lên nó, không đo chuyển động của nó. Một điện thoại nằm yên trên bàn đọc 9,81 m/s², lực đẩy của mặt bàn chống lại trọng lực. Một điện thoại rơi tự do đọc gần bằng không, vì không có gì đẩy nó. Khoảng thời gian nó đọc gần không là thời gian rơi, để so với $T = \sqrt{2h/g}$ (@fig:gop-drop-setup).

::: figure fig:gop-drop-setup {fig=f5-01-drop-setup width=1}
Cách bố trí bài thực hành. Một chiếc đệm dày nằm trên giường. Một dải băng dính trên tường bên cạnh đánh dấu độ cao $h = 0{,}80$ m tính từ mặt trên của đệm, đo bằng thước dây. Điện thoại được cầm nằm ngang, mép dưới ngang vạch, rồi rơi thẳng xuống giữa đệm.
:::

::: lab lab:gop-phone-drop (Một điện thoại rơi tự do) {kind=home kit=phone}
*Mục tiêu.* Đo thời gian rơi của một điện thoại từ 0,80 m bằng chính gia tốc kế của nó. Tìm khoảng rơi tự do bằng hàm `Interval` và một phép kiểm thử của hàm đó. So trung bình của năm lần thả với $\sqrt{2h/g}$.

*Dụng cụ.* Một điện thoại có phyphox [@staacks2018], ứng dụng ghi gia tốc kế và xuất số đọc ra dạng CSV. Một chiếc đệm dày trên giường hoặc ghế sofa. Một thước dây, một dải băng dính và một máy tính có Go.

*Các bước.*

1. Đặt đệm ở giữa giường. Dán băng dính lên tường bên cạnh, cao hơn mặt trên của đệm 0,80 m. Đọc độ cao chính xác tới vài milimét.
2. Mở thí nghiệm "Acceleration with g" trong phyphox. Đồ thị độ lớn gia tốc của nó phải đọc khoảng 9,8 m/s² khi điện thoại nằm yên. Thông tin về cảm biến cho biết tần số lấy mẫu; nhiều điện thoại cho 100 đến 500 số đọc mỗi giây.
3. Cầm điện thoại nằm ngang trên đệm, mép dưới ngang vạch. Bắt đầu ghi, đợi một giây rồi mở tay. Đừng đẩy hay xoay điện thoại khi thả.
4. Dừng ghi khi điện thoại đã nằm yên trên đệm, và xuất số đọc ra dạng CSV. Lặp lại cho năm lần thả.
5. Đọc mỗi tệp vào hai slice, các thời điểm và các độ lớn, như trong @exr:gop-read-csv. Gọi `Interval` với ngưỡng 3 m/s², và in ra thời điểm cuối trừ thời điểm đầu.
6. Tìm trung bình của năm khoảng, độ lệch chuẩn của chúng và độ bất định của trung bình. So trung bình với $\sqrt{2h/g}$ và độ bất định của nó suy từ độ bất định của $h$.

::: safety
Chỉ thả điện thoại xuống một chiếc đệm dày trên giường hoặc ghế sofa, từ độ cao không quá 1 m. Không bao giờ thả nó trên sàn cứng. Để điện thoại trong vỏ. Kiểm tra rằng đệm nằm dưới điện thoại trước mỗi lần thả.
:::
:::

## Tìm chuyển động rơi trong các số đọc

Các số đọc lúc nằm yên phân tán quanh 9,81 m/s², còn các số đọc lúc bay phân tán quanh không. Một cú chạm vào điện thoại lúc nằm yên có thể đưa một hai số đọc xuống dưới ngưỡng. Hàm `Interval` chỉ giữ dãy số đọc dài nhất nằm dưới ngưỡng:

```go file=examples/F5/freefall/freefall.go region=interval
// Interval returns the start and the end of the longest run of readings
// whose magnitude a is below thr. The run starts at its first reading and
// ends at the first reading after it, so end - start counts whole samples.
// A run still going at the last reading is not counted.
func Interval(t, a []float64, thr float64) (start, end float64) {
    best, first := -1.0, -1
    for i := range a {
        if a[i] < thr {
            if first < 0 {
                first = i
            }
            continue
        }
        if first >= 0 && t[i]-t[first] > best {
            best, start, end = t[i]-t[first], t[first], t[i]
        }
        first = -1
    }
    return start, end
}
```

Phép kiểm thử của nó trong `freefall_test.go` tạo các số đọc ở 400 Hz. Có 200 mẫu lúc nằm yên với một cú chạm dài hai mẫu, rồi 162 mẫu lúc bay, rồi tới đệm. Nó đòi khoảng từ 0,500 đến 0,905 s, tức là bỏ qua cú chạm. Một phép kiểm thử thứ hai đòi một khoảng rỗng khi không có số đọc nào xuống dưới ngưỡng. Hãy viết phép kiểm thử trước khi tin hàm với các số đọc thật.

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho năm lần thả từ một vạch cao hơn đệm 0,800 m, lấy mẫu ở 400 Hz. Tay giữ điện thoại ở vạch với độ phân tán 4 mm giữa các lần thả. Lúc nằm yên, độ lớn phân tán 0,04 m/s² quanh 9,81 m/s², còn lúc bay nó đọc trung bình 0,08 m/s². Chuyển động bay kéo dài $\sqrt{2h/g}$ với độ cao của từng lần thả, không có không khí. Trên đệm, số đọc tăng tới 45 m/s² rồi giảm lại trong vòng 0,05 s. @fig:gop-drop-readings cho thấy lần thả đầu tiên.

::: figure fig:gop-drop-readings {fig=f5-01-drop-readings width=1}
Các số đọc mô phỏng của bài thực hành. (a) Độ lớn gia tốc trong lần thả đầu tiên theo thời gian, ở 400 Hz. Nó đọc 9,81 m/s² khi ở trong tay và gần không khi bay, từ 0,5875 đến 0,9950 s (phần tô). Sau đó nó đạt đỉnh khoảng 45 m/s² trên đệm và dao động tắt dần. Đường đứt nét là ngưỡng 3 m/s². (b) Khoảng thời gian của năm lần thả (các chấm), ở 0,4025; 0,4050 và 0,4075 s. Đường thẳng là $\sqrt{2h/g} = 0{,}403924$ s với $h = 0{,}800$ m, kèm một dải $\pm 0{,}76$ ms suy từ độ bất định của vạch.
:::

Năm khoảng thời gian, tính bằng giây:

| Lần thả | Đầu | Cuối | Số mẫu | Khoảng |
| --- | --- | --- | --- | --- |
| 1 | 0,5875 | 0,9950 | 163 | 0,4075 |
| 2 | 0,5025 | 0,9050 | 161 | 0,4025 |
| 3 | 0,4925 | 0,8975 | 162 | 0,4050 |
| 4 | 0,5825 | 0,9875 | 162 | 0,4050 |
| 5 | 0,4975 | 0,9025 | 162 | 0,4050 |

Mỗi khoảng là một số nguyên lần mẫu 2,5 ms. Trung bình là $\bar{t} = \qty{0.405000}{s}$, với độ lệch chuẩn $s = \qty{1.77}{ms}$. Độ bất định của trung bình là $s/\sqrt{5} = \qty{0.79}{ms}$.

Chuyển động rơi chính xác từ $h = \qty{0.800}{m}$ mất $T = \sqrt{2 \times 0{,}800/9{,}80665} = \qty{0.403924}{s}$. Thước dây đọc vạch với độ bất định chuẩn 3 mm. Vì $T \propto h^{1/2}$, điều đó cho $u(T) = T\,u(h)/(2h) = \qty{0.76}{ms}$. Trung bình nằm sau $T$ một khoảng $\qty{1.08}{ms}$. Hai độ bất định độc lập với nhau, nên hiệu có độ bất định $\sqrt{0{,}79^2 + 0{,}76^2} = \qty{1.09}{ms}$. Hiệu bằng 0,98 lần độ bất định của nó, nên các số đọc phù hợp với chuyển động rơi chính xác.

## Các số đọc nói gì

Độ phân tán 1,77 ms có hai phần. Tay giữ điện thoại cao hơn hoặc thấp hơn 4 mm mỗi lần, làm $T$ dời đi khoảng 1,0 ms. Việc lấy mẫu góp phần còn lại. Đầu của một dãy là mẫu đầu tiên sau lúc thả, muộn nhiều nhất một mẫu. Cuối của nó muộn nhiều nhất một mẫu sau khi số đọc vượt ngưỡng. Hiệu của hai độ trễ như vậy phân tán bằng chu kì chia cho $\sqrt{6}$, tức là 1,02 ms với chu kì 2,5 ms. Tính trung bình, hai độ trễ triệt tiêu nhau.

Có một độ trễ không triệt tiêu. Trên đệm, số đọc tăng từ không, và nó chỉ vượt 3 m/s² sau một lúc. Với đệm của mô phỏng, tăng tới 45 m/s² theo nửa hình sin trong 0,05 s, độ trễ đó là $(0{,}05/\pi)\arcsin(3/45) = \qty{1.06}{ms}$. Nó giải thích gần trọn hiệu 1,08 ms. Một chiếc đệm mềm hơn sẽ làm nó dài hơn, còn một ngưỡng thấp hơn sẽ làm nó ngắn hơn. Dù vậy, ngưỡng vẫn phải cao hơn hẳn độ phân tán của các số đọc lúc bay.

Mô phỏng bỏ qua hai hiệu ứng mà một lần rơi thật có. Một điện thoại rơi nằm ngang chịu lực cản của không khí, và @exr:gop-drop-air tìm ra rằng nó chạm đệm muộn khoảng 2 ms. Một điện thoại xoay khi rơi đọc lực đẩy hướng về trục quay. Lực đẩy đó là $\omega^2 r$ với một cảm biến ở khoảng cách $r$ tới trục. Một kết quả thật nằm sau $T$ vài mili giây chỉ về một trong hai hiệu ứng này. Nó không chỉ về một lỗi trong `Interval`, vốn đã được phép kiểm thử của nó kiểm tra.

::: check chk:gop-lab
1. Một điện thoại lấy mẫu ở 100 Hz. Chỉ riêng việc lấy mẫu có thể làm một khoảng đơn lẻ khác thời gian rơi bao nhiêu?
2. Vì sao `Interval` giữ dãy dài nhất dưới ngưỡng mà không giữ dãy đầu tiên?
3. Vạch được đọc với $u(h) = \qty{1}{mm}$. Tìm $u(T)$ với $h = 0{,}800$ m.
:::

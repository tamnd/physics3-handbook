---
title: Kiểm thử
source: content/F5-computational-physics/01-go-for-physicists/04-gop-tests.md
source_hash: "dbdf4103"
translator: agent
reviewed_by: ""
---

Một chương trình chạy được và in ra một con số mới chỉ cho thấy rằng nó chạy được. Để tin con số đó, ta cần một trường hợp đã biết đáp số, và một đoạn mã so sánh hai giá trị mỗi khi chương trình thay đổi. Go có sẵn một công cụ cho việc này, và thói quen dùng nó là kĩ năng chính của chương này.

## Phép kiểm thử đầu tiên

Một phép kiểm thử nằm trong một tệp có tên kết thúc bằng `_test.go`, cạnh mã mà nó kiểm thử. Mỗi phép kiểm thử là một hàm có tên bắt đầu bằng `Test` và có đối số là một `*testing.T`. Đây là một phép kiểm thử `FallTime` với thời gian của @ex:gop-drop:

```go file=examples/F5/fall/fall_test.go region=exact
func TestFallTime(t *testing.T) {
    got := FallTime(20, gn)
    want := 2.019620 // s, from sqrt(2 × 20/9.80665)
    if math.Abs(got-want) > 5e-7 {
        t.Errorf("FallTime(20, gn) = %.7f s, want %.6f s", got, want)
    }
}
```

Hằng `gn` bằng 9,80665, được khai báo một lần ở đầu tệp. Lệnh `go test ./F5/fall` trong thư mục `examples/` biên dịch gói cùng các phép kiểm thử của nó và chạy mọi hàm `Test`. Nó in ra `ok` cùng thời gian đã chạy, hoặc thông báo của từng `t.Errorf` đã kích hoạt.

Một **kiểm thử đơn vị** kiểm tra một phần nhỏ của chương trình, chẳng hạn một hàm, với một đáp số biết được từ bên ngoài mã. Ở đây đáp số đến từ một phép tính tay. Dung sai $5 \times 10^{-7}$ s bằng nửa đơn vị của chữ số cuối của `want`, vốn có sáu chữ số thập phân. Một phép kiểm thử không bao giờ so sánh hai số dấu phẩy động xem có bằng nhau không. Chương 2 cho thấy vì sao: hai cách tính cùng một giá trị có thể khác nhau ở chữ số cuối trong 16 chữ số của chúng.

Phép kiểm thử qua được, và những lần sửa mã về sau sẽ chạy lại nó. Nếu ai đó sửa công thức thành `math.Sqrt(h / g)`, phép kiểm thử thất bại ngay và nói sai bao nhiêu. Đó là toàn bộ giá trị của nó: một trường hợp đã biết, khi hỏng thì báo to.

## Dung sai suy ra từ phương pháp

Hàm `Land` không có đáp số chính xác để so sánh, vì nó tính chuyển động rơi theo từng bước. Nhưng nó có một chuyển động rơi chính xác ở gần, và ta biết đáp số của nó phải cách chuyển động đó bao xa. Một phép kiểm thử đòi khớp tới $10^{-12}$ s sẽ thất bại với mã đúng. Một phép kiểm thử cho phép sai cả một giây sẽ qua được với gần như mọi đoạn mã. Dung sai phải đến từ sai số của phương pháp.

@eq:gop-euler-path cho sai số đó. Kí hiệu $t_\mathrm{L}$ là thời điểm các bước chạm đất và $e = t_\mathrm{L} - T$ là sai số. Độ cao của các bước nằm trên parabol $P(t) = h + g\,\Delta t^2/8 - (g/2)(t - \Delta t/2)^2$, bằng không tại $\Delta t/2 + \sqrt{T^2 + \Delta t^2/4}$. Vì $\sqrt{T^2 + x^2} \le T + x^2/(2T)$, điểm không đó nằm sau $T$ nhiều nhất là $\Delta t/2 + \Delta t^2/(8T)$. Đường gấp khúc nối các điểm của $P$, mà $P$ cong xuống, nên đường gấp khúc nằm dưới $P$ và chạm đất không muộn hơn. Trong một bước, nó thấp hơn $P$ nhiều nhất là $g\,\Delta t^2/8$, khoảng cách lớn nhất giữa một parabol có độ cong $g$ và một dây cung rộng $\Delta t$. Tại $t = T + \Delta t/2$, $P$ bằng đúng $g\,\Delta t^2/8$, nên đường gấp khúc chưa chạm đất. Gộp lại ta có
$$ \frac{\Delta t}{2} \le e \le \frac{\Delta t}{2} + \frac{\Delta t^2}{8T} . $$ {#eq:gop-bound}
Bất đẳng thức này đúng cho một lần thả từ trạng thái nghỉ trong một trường đều không có không khí, với mọi $h > 0$ và mọi $\Delta t > 0$. Khi đó sai số bằng nửa bước, lớn hơn một chút khi bước dài.

Phép kiểm thử của `Land` cho phép sai số lớn tới một bước:

```go file=examples/F5/fall/fall_test.go region=tolerance
func TestLand(t *testing.T) {
    dt := 0.01 // s
    got, want := Land(20, gn, dt), FallTime(20, gn)
    if math.Abs(got-want) > dt {
        t.Errorf("Land(20, gn, %g) = %.6f s, want %.6f s within %g s",
            dt, got, want, dt)
    }
}
```

::: example ex:gop-tolerance (Chọn dung sai)
Với $h = 20$ m và $\Delta t = 0{,}01$ s, `Land` cho $e = \qty{0.0050000}{s}$. Đánh giá ba dung sai theo việc chúng có cho mã này qua không và có làm ba phiên bản lỗi của nó thất bại không. Phiên bản A trả về thời điểm của bước đầu tiên dưới mặt đất, không nội suy. Phiên bản B dùng $g = \qty{9.81}{m/s^2}$ trong vòng lặp. Phiên bản C cập nhật $v$ trước $y$, nên vận tốc mới làm quả bóng dịch chuyển.

*Sai số của các lỗi.* Chạy từng phiên bản cho $e = \qty{0.010380}{s}$ với A, $\qty{0.004655}{s}$ với B và $\qty{-0.005000}{s}$ với C.

*Dung sai $10^{-9}$ s.* Mã đúng thất bại. Một phép kiểm thử như vậy là sai, và người đọc thấy nó thất bại sẽ quen bỏ qua nó.

*Dung sai $\Delta t$.* Mã đúng qua được. Phiên bản A thất bại, nhưng chỉ suýt soát. Phiên bản B và C qua được: B lệch 0,03 phần trăm ở $g$, còn C chạm đất sớm đúng nửa bước, bằng lượng mà mã đúng chạm đất muộn.

*Cửa sổ của @eq:gop-bound.* Sai số phải nằm từ 0,0050000 đến $\qty{0.0050062}{s}$. Mã đúng qua được, và cả ba lỗi đều thất bại. Cửa sổ này là phép kiểm thử chặt nhất, và tệp `fall_test.go` giữ nó dưới tên `TestBound` cho bốn độ cao và nhiều bước. Dung sai $\Delta t$ được giữ lại như một phép kiểm tra nhanh mà thông báo thất bại dễ đọc.
:::

Bài học này mang tính tổng quát. Một phép kiểm thử một phương pháp số cần độ lớn sai số của phương pháp, cùng với dấu của nó khi sai số có dấu. Một phép kiểm thử có dung sai chọn bừa hoặc làm mã tốt thất bại, hoặc cho mã xấu qua.

## Nhiều trường hợp từ một bảng

Một trường hợp có thể qua nhờ may mắn, như phiên bản B đã qua được dung sai $\Delta t$. Một phép kiểm thử theo bảng chạy cùng một phép kiểm tra trên một bảng các trường hợp:

```go file=examples/F5/fall/fall_test.go region=table
func TestLandTable(t *testing.T) {
    cases := []struct {
        name  string
        h, dt float64 // m, s
    }{
        {"table", 0.8, 0.001},
        {"window", 5, 0.01},
        {"tower", 56, 0.01},
        {"long step", 20, 0.1},
    }
    for _, c := range cases {
        got, want := Land(c.h, gn, c.dt), FallTime(c.h, gn)
        if math.Abs(got-want) > c.dt {
            t.Errorf("%s: Land = %.6f s, want %.6f s within %g s",
                c.name, got, want, c.dt)
        }
    }
}
```

Kiểu của các trường hợp được viết ngay tại chỗ, dưới dạng một `struct` có ba trường, và mỗi dòng của bảng là một trường hợp. Thêm một trường hợp chỉ tốn một dòng. Tên của mỗi trường hợp xuất hiện trong thông báo thất bại, nên người đọc biết trường hợp nào hỏng. @fig:gop-table-test cho thấy sai số của mỗi trường hợp dưới dạng một phần của dung sai.

::: figure fig:gop-table-test {fig=f5-01-table-test width=1}
Bốn trường hợp của phép kiểm thử theo bảng cho `Land`: thả 0,8 m từ mặt bàn với bước 1 ms, 5 m từ cửa sổ và 56 m từ một tòa tháp với 10 ms, và 20 m với 0,1 s. Mỗi thanh là sai số của thời điểm chạm đất chia cho dung sai $\Delta t$. Cả bốn nằm ở 0,500 đến 0,501, nửa đường tới đường nét đứt ở 1, nơi một trường hợp sẽ thất bại.
:::

## Kiểm thử hội tụ

Các phép kiểm thử cho tới giờ đều so với một đáp số chính xác. Phần lớn mô hình không có đáp số như vậy, nhưng vẫn kiểm thử được. Một phương pháp bậc $p$ có sai số giảm theo một lũy thừa của bước,
$$ e(\Delta t) \approx C\,\Delta t^p , \qquad p \approx \log_2 \frac{e(\Delta t)}{e(\Delta t/2)} , $$
với các bước đủ nhỏ để số hạng đầu chiếm ưu thế. Chia đôi bước thì sai số chia cho $2^p$. Một **kiểm thử hội tụ** chạy một mô hình với một dãy bước và kiểm tra rằng sai số của nó giảm theo tốc độ ứng với bậc của phương pháp. Phương pháp Euler có $p = 1$, nên mỗi lần chia đôi bước sẽ chia đôi sai số:

```go file=examples/F5/fall/fall_test.go region=convergence
func TestOrder(t *testing.T) {
    exact := FallTime(20, gn)
    dt := 0.1
    prev := Land(20, gn, dt) - exact
    for i := 0; i < 6; i++ {
        dt /= 2
        e := Land(20, gn, dt) - exact
        if r := prev / e; math.Abs(r-2) > 0.1 {
            t.Errorf("at dt = %g s the error fell by %.3f, want 2", dt, r)
        }
        prev = e
    }
}
```

Sáu tỉ số nằm trong khoảng từ 1,996 đến 2,007. @fig:gop-convergence vẽ các sai số trên trục lôgarit, nơi một luật lũy thừa là một đường thẳng có hệ số góc $p$. @fig:gop-ratio vẽ $e/\Delta t$, đại lượng mà @eq:gop-bound giữ trong một dải hẹp phía trên 1/2.

::: figure fig:gop-convergence {fig=f5-01-convergence width=1}
Sai số của thời điểm chạm đất do `Land` tính cho một lần thả từ 20 m theo bước, trên trục lôgarit, với $\Delta t$ từ 0,1 s giảm dần mỗi lần một nửa tới 0,0015625 s (chấm). Các chấm nằm trên một đường thẳng có hệ số góc 1: sai số giảm từ 0,0501 s xuống 0,00078 s khi bước giảm 64 lần. Đường nét đứt là dung sai $\Delta t$ của `TestLand`, ở mọi chỗ đều lớn gấp 2 lần các sai số.
:::

::: figure fig:gop-ratio {fig=f5-01-ratio width=1}
Tỉ số $e/\Delta t$ của sai số thời điểm chạm đất với bước theo bước, cho cùng bảy lần chạy đó (chấm), cùng dải của @eq:gop-bound từ 1/2 đến $1/2 + \Delta t/(8T)$ được tô bóng. Tỉ số bằng 0,5010 tại 0,1 s và 0,5019 tại 0,05 s, và nằm dưới 0,5001 với ba bước ngắn nhất. Nó lên xuống bên trong dải, vì vị trí của thời điểm chạm đất trong bước cuối thay đổi theo bước.
:::

Một phép kiểm thử hội tụ không cần đáp số chính xác khi nó so sánh mô hình với chính nó. Với ba lần chạy ở $\Delta t$, $\Delta t/2$ và $\Delta t/4$, hiệu giữa các kết quả đóng vai trò của các sai số (@exr:gop-self-convergence). Đây là phép kiểm thử mà các chương sau dùng cho những mô hình chưa ai biết đáp số.

Phép kiểm thử hội tụ kiểm tra bậc, không kiểm tra phương pháp. Phiên bản C của @ex:gop-tolerance cũng có bậc 1, và nó qua được `TestOrder`. Một bộ kiểm thử cần nhiều loại: một trường hợp đã biết, một cửa sổ từ phép phân tích sai số, và một tốc độ hội tụ.

## Kiểm thử các kiểu

Một phép kiểm thử cũng có thể canh giữ phép đổi đơn vị của @sec:gop-types-functions:

```go file=examples/F5/units/units_test.go region=convert
func TestConvert(t *testing.T) {
    burn := PoundForceSecond(1)
    got := Total(NewtonSecond(1), burn.NewtonSeconds())
    if math.Abs(float64(got)-5.4482216152605) > 1e-12 {
        t.Errorf("1 N s + 1 lbf s = %.13f N s, want 5.4482216152605", got)
    }
}
```

`Total` chỉ cộng các xung lượng kiểu `NewtonSecond`, nên phép kiểm thử phải đổi lần đốt trước. Phép kiểm thử ghim hệ số tới mọi chữ số của nó. Sau này, nếu ai đó sửa mã và gõ `4.45` thay vào đó, phép kiểm thử sẽ thất bại.

## Một phép kiểm thử qua được có nghĩa là gì

Một phép kiểm thử qua được cho thấy mã cho đáp số đúng với các trường hợp đã kiểm thử, trong phạm vi dung sai. Nó không cho thấy mã đúng với các trường hợp khác. Mỗi phép kiểm thử nên được chọn để thất bại với một lỗi dễ xảy ra: một công thức sai, một hệ số bị mất, một bước sai thứ tự, một đơn vị bị đọc nhầm. Lệnh `go test -cover` báo tỉ lệ các dòng mã mà các phép kiểm thử chạy qua. Một dòng không phép kiểm thử nào chạy qua thì chưa bao giờ được kiểm tra.

::: check chk:gop-tests
1. Một phép kiểm thử so sánh tốc độ tính được 19,805706248 m/s với `want := 19.805706`. Dung sai nào là phù hợp?
2. Dùng @eq:gop-bound để cho cửa sổ của sai số của `Land` với $h = 5$ m và $\Delta t = 0{,}01$ s.
3. Một phương pháp cho các sai số 0,0800; 0,0201 và 0,0050 ở các bước 0,2; 0,1 và 0,05. Bậc của nó là bao nhiêu?
:::

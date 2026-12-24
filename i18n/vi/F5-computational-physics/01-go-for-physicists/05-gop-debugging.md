---
title: Tìm lỗi
source: content/F5-computational-physics/01-go-for-physicists/05-gop-debugging.md
source_hash: "ed0e3c1d"
translator: agent
reviewed_by: ""
---

Một phép kiểm thử thất bại cho biết có gì đó sai, nhưng không nói sai ở đâu. Mục này theo một lỗi từ phép kiểm thử đã bắt được nó tới dòng mã gây ra nó. Trên đường đi ta gặp thêm ba công cụ của Go: dòng in, trình gỡ lỗi và `go vet`. Mục kết thúc bằng một phép kiểm thử loại khác, phép đo thời gian mà một bước tốn.

## Một lỗi qua được một phép kiểm thử

Có người sửa cho gọn hàm `Land` và chuyển lệnh cập nhật vận tốc lên đầu vòng lặp. Vòng lặp mới là phiên bản C của @ex:gop-tolerance:

```go file=examples/F5/faults/faults.go region=swapped
t, y, v := 0.0, h, 0.0
for {
    v -= g * dt // the new velocity moves the ball
    next := y + v*dt
    if next <= 0 {
        return t - y/v
    }
    t, y = t+dt, next
}
```

Mã biên dịch được và chạy được. Với lần thả từ 20 m và $\Delta t = 0{,}01$ s, nó trả về 2,0146200 s, gần với $T = \qty{2.019620}{s}$. Không có gì trên màn hình trông sai cả. Lệnh `go test ./F5/fall` thì không đồng ý. Kết quả của nó dài, và lần thất bại đầu tiên của `TestBound` là:

```text
--- FAIL: TestBound (0.00s)
    fall_test.go:131: h = 0.8 m, dt = 0.2 s: error -0.099981 s outside [0.100000, 0.112379]
```

`TestNumbers` cũng thất bại. Với $\Delta t = 0{,}1$ s, nó báo sai số $\qty{-0.0499038}{s}$ trong khi cần $\qty{+0.050096}{s}$. `TestOrder`, `TestLand` và `TestLandTable` đều qua được.

Hãy đọc các lần thất bại trước khi động vào mã. Sai số giữ nguyên độ lớn nhưng đổi dấu, với mọi độ cao và mọi bước. Một hằng số sai sẽ làm đổi độ lớn, và một thừa số bị mất sẽ làm đổi bậc. Dấu bị lật của nửa bước chỉ về thứ tự của hai lệnh cập nhật. @fig:gop-swapped cho thấy quy luật đó. Các tỉ số của phép kiểm thử hội tụ nằm gần 2 với cả hai phiên bản. Còn cửa sổ thì thấy hai hàng điểm ở hai phía của số không.

::: figure fig:gop-swapped {fig=f5-01-swapped width=1}
Hàm `Land` đúng và phiên bản C, vốn cập nhật vận tốc trước, với lần thả từ 20 m. Chấm đặc là mã đúng, chấm rỗng là phiên bản C. (a) Tỉ số của hai sai số liên tiếp khi bước giảm một nửa. Cả hai nhóm đều nằm trong dải từ 1,9 đến 2,1, nên cả hai đều qua được phép kiểm thử hội tụ. (b) Sai số chia cho bước. Mã đúng nằm ngay trên 1/2, bên trong cửa sổ của @eq:gop-bound. Phiên bản C nằm ngay trên $-1/2$, bên ngoài cửa sổ.
:::

## In trạng thái ra

Cách dò nhanh nhất là một dòng in ở đầu vòng lặp, `fmt.Printf("t %.1f  y %.6f  v %.6f\n", t, y, v)`. Một trường hợp ngắn với bước dài cho ít dòng để đọc. Với $h = 0{,}8$ m và $\Delta t = 0{,}2$ s, vòng lặp đúng in ra

```text
t 0.0  y 0.800000  v 0.000000
t 0.2  y 0.800000  v -1.961330
t 0.4  y 0.407734  v -3.922660
```

và chạm đất tại 0,503943 s. Phiên bản C in ra

```text
t 0.0  y 0.800000  v 0.000000
t 0.2  y 0.407734  v -1.961330
```

và chạm đất tại 0,303943 s. Theo @eq:gop-euler-path, độ cao sau một bước là $h - g t_1 (t_1 - \Delta t)/2 = h$, vì một quả bóng đứng yên không di chuyển trong bước đầu tiên. Phiên bản C đã dời nó đi 0,392266 m. Lỗi nằm ở lần lặp đầu tiên, trước cả khi mặt đất xuất hiện. Hãy bỏ dòng in đi khi nó đã xong việc. Nếu không, nó sẽ lẫn vào kết quả của `fallcsv` và làm hỏng tệp.

Một *trình gỡ lỗi* dừng một chương trình đang chạy tại một dòng đã chọn và cho xem các biến của nó, không cần sửa mã. Trình gỡ lỗi thường dùng cho Go là chương trình `dlv`. Lệnh `dlv test ./F5/fall -- -test.run TestLateLanding` chạy các phép kiểm thử dưới nó. Sau đó `break` đặt một điểm dừng tại một dòng, `continue` chạy tới đó, `print y` cho xem một giá trị và `next` bước một dòng. Một điểm dừng có thể kèm điều kiện, như `y < 0.5`, rất có ích khi vòng lặp chạy 20 000 lần. Với một vòng lặp ba lần, dòng in nhanh hơn. Với một lỗi nằm sâu trong một chương trình lớn, trình gỡ lỗi đỡ được nhiều lần sửa.

## Một phép kiểm thử giữ lỗi ở ngoài

Lỗi được sửa bằng cách chuyển dòng đó về chỗ cũ. Nó có thể quay lại theo đúng cách ấy, trong lần sửa cho gọn tiếp theo. Một **kiểm thử hồi quy** giữ trong bộ kiểm thử trường hợp đã làm lộ một lỗi, để lỗi đó không thể quay lại mà không ai hay:

```go file=examples/F5/fall/fall_test.go region=regression
// TestLateLanding keeps the case that exposed the swapped update order
// of version C, so that the fault cannot come back unnoticed.
func TestLateLanding(t *testing.T) {
    h, dt := 0.8, 0.2 // m, s
    if e := Land(h, gn, dt) - FallTime(h, gn); e < dt/2 {
        t.Errorf("Land(%g, gn, %g) lands %.6f s after T, want at least %g s",
            h, dt, e, dt/2)
    }
}
```

`TestBound` đã bắt được phiên bản C, nên phép kiểm thử mới có vẻ thừa. Nhưng không phải vậy. Trường hợp của nó là trường hợp nhỏ nhất làm lộ lỗi, và lời chú thích của nó gọi tên lỗi. Khi nó thất bại, người đọc biết ngay cái gì đã quay lại. Cờ `-v` liệt kê từng phép kiểm thử khi nó chạy. Với phiên bản C, lệnh `go test -run 'TestOrder|TestLateLanding' -v ./F5/fall` in ra

```text
=== RUN   TestOrder
--- PASS: TestOrder (0.00s)
=== RUN   TestLateLanding
    fall_test.go:144: Land(0.8, gn, 0.2) lands -0.099981 s after T, want at least 0.1 s
--- FAIL: TestLateLanding (0.01s)
```

## Những lỗi mà vet tìm ra

Lệnh `go vet ./F5/...` đọc mã để tìm những chỗ sai biên dịch được nhưng gần như luôn là sai. Một lỗi hay gặp là một mã định dạng của `Printf` không hợp với giá trị của nó. Hãy viết `%d` cho tỉ số `r` trong `TestOrder`, và vet đáp lại

```text
F5/fall/fall_test.go:73:45: (*testing.common).Errorf format %d has arg r of wrong type float64
```

Các con số cho biết dòng và cột. Nếu không có vet, lỗi chỉ lộ ra khi phép kiểm thử thất bại, vào lúc tệ nhất. Khi đó thông báo sẽ chứa một trường bị méo bắt đầu bằng `%!d(float64=` thay cho tỉ số. Lệnh `go test` tự chạy phép kiểm tra này của vet, và nó dừng với `[build failed]` trước khi phép kiểm thử nào chạy.

## Giá của một bước

Một phép đo hiệu năng (benchmark) đo thời gian mà mã cần. Hàm của nó bắt đầu bằng `Benchmark` và nhận một `*testing.B`:

```go file=examples/F5/fall/fall_test.go region=bench
func BenchmarkLand(b *testing.B) {
    for _, dt := range []float64{0.1, 0.01, 0.001, 0.0001} {
        b.Run(fmt.Sprint(dt), func(b *testing.B) {
            for b.Loop() {
                Land(20, gn, dt)
            }
        })
    }
}
```

Mỗi `b.Run` tạo một trường hợp mang tên bước của nó. Vòng lặp `for b.Loop()` lặp lại lời gọi cho tới khi thời gian đo ổn định, và công cụ báo thời gian trung bình của một lời gọi. Cờ `-bench` nêu các phép đo hiệu năng cần chạy, và `-run '^$'` bỏ qua các phép kiểm thử. Ba lần chạy mỗi trường hợp trên một máy chủ dùng chung có 8 lõi cho kết quả

```text
$ go test -run '^$' -bench Land -count 3 ./F5/fall
BenchmarkLand/0.1-8          10763901        126.5 ns/op
BenchmarkLand/0.1-8          17809684         71.60 ns/op
BenchmarkLand/0.1-8          11749918        101.1 ns/op
BenchmarkLand/0.01-8          1000000       1135 ns/op
BenchmarkLand/0.01-8          1000000       1406 ns/op
BenchmarkLand/0.01-8          1000000       1018 ns/op
BenchmarkLand/0.001-8          364732      10697 ns/op
BenchmarkLand/0.001-8          122007      10779 ns/op
BenchmarkLand/0.001-8          107722       9996 ns/op
BenchmarkLand/0.0001-8          15078      94069 ns/op
BenchmarkLand/0.0001-8          10000     117176 ns/op
BenchmarkLand/0.0001-8          11236     100881 ns/op
```

Cột giữa là số lời gọi đã đo, cột cuối là thời gian của mỗi lời gọi. Vòng lặp của `Land` chạy 21, 203, 2021 và 20 197 lần với bốn bước. Thời gian tăng theo tỉ lệ thuận, như @fig:gop-cost cho thấy.

Ba lần chạy của một trường hợp khác nhau tới 1,8 lần, vì các công việc khác dùng chung máy. Một lần chạy sớm hơn một giờ cho 137 đến 154 µs với bước ngắn nhất. Công việc khác chỉ có thể làm một lần chạy chậm đi, nên lần nhanh nhất trong vài lần chạy là ước lượng tốt nhất của giá. Hãy báo nó kèm máy, phiên bản Go và độ phân tán.

::: figure fig:gop-cost {fig=f5-01-cost width=1}
Thời gian của một lời gọi `Land` với lần thả từ 20 m theo số lần lặp của vòng lặp, trên các trục logarit. Mỗi bước trong bốn bước từ 0,1 s đến 0,0001 s được chạy ba lần (các chấm). Đường thẳng là giá 4,66 ns mỗi lần lặp, lấy từ lần chạy nhanh nhất của bước ngắn nhất. Độ phân tán của các chấm lớn nhất với những lời gọi ngắn nhất.
:::

::: example ex:gop-step-cost (Giá của một bước)
Dùng lần chạy nhanh nhất của `BenchmarkLand` để tìm giá của một lần lặp. Rồi tìm thời gian `Land` cần cho lần thả từ 20 m với sai số 1 µs.

*Giá của một lần lặp.* Lời gọi nhanh nhất với $\Delta t = 0{,}0001$ s mất 94 069 ns cho 20 197 lần lặp. Một lần lặp tốn $94\,069/20\,197 = \qty{4.66}{ns}$.

*Bước.* Theo @eq:gop-bound, sai số của `Land` gần bằng $\Delta t/2$. Sai số 1 µs cần $\Delta t = \qty{2}{\micro s}$.

*Thời gian.* Khi đó vòng lặp chạy $\lfloor 2{,}019621/(2 \times 10^{-6}) \rfloor + 1 = 1\,009\,811$ lần. Với 4,65758 ns mỗi lần lặp, lời gọi mất $\qty{4.70}{ms}$.

Giá của phương pháp Euler tăng theo nghịch đảo của sai số. Mỗi thừa số 1000 nữa về độ chính xác tốn một thừa số 1000 về thời gian, nên sai số 1 ns sẽ mất 4,7 s. Chương 6 xây dựng các phương pháp có sai số giảm theo $\Delta t^4$, với chúng cùng thừa số ấy chỉ làm thời gian tăng khoảng 5,6 lần.
:::

Phép đo hiệu năng cũng là một phép kiểm thử. Một thay đổi làm một bước chậm đi mười lần vẫn qua mọi phép kiểm thử về độ đúng. Chỉ một phép đo hiệu năng chạy trước và sau thay đổi mới cho thấy sự mất mát đó.

::: check chk:gop-debugging
1. Một phép kiểm thử báo sai số $-0{,}00500$ s trong khi cửa sổ của @eq:gop-bound đòi từ $+0{,}00500$ đến $\qty{0.00501}{s}$. Dấu đó gợi ý loại lỗi nào?
2. Vì sao một phép kiểm thử hồi quy dùng trường hợp nhỏ nhất làm lộ lỗi?
3. Ba lần chạy một phép đo hiệu năng cho 410, 395 và 520 ns mỗi lời gọi. Bạn báo con số nào làm giá, và vì sao?
:::

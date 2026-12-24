---
title: Hàm, vòng lặp và kiểu
source: content/F5-computational-physics/01-go-for-physicists/02-gop-types-functions.md
source_hash: "59b6c80a"
translator: agent
reviewed_by: ""
---

Chương trình đầu tiên tính một trường hợp rồi dừng. Một mô hình cần cùng phép tính đó cho nhiều độ cao, nhiều bước và nhiều trường. Nó cũng cần một cách theo dõi một chuyển động không có công thức. Mục này xây dựng cả hai từ ba thành phần của Go: hàm, vòng lặp và kiểu.

## Hàm

Một hàm gói một phép tính dưới một cái tên. Đây là thời gian rơi dưới dạng một hàm của độ cao và của trường:

```go file=examples/F5/fall/fall.go region=falltime
// FallTime returns the time of a drop from rest through the height h
// in the field g, with no air.
func FallTime(h, g float64) float64 {
    return math.Sqrt(2 * h / g)
}
```

Dòng `func FallTime(h, g float64) float64` nói rằng hàm nhận hai đối số `float64` và trả về một giá trị. Lời chú thích phía trên bắt đầu bằng tên của hàm, như Go yêu cầu. Công cụ `go doc` in ra các chú thích như vậy, nên chúng là sách hướng dẫn của mã. Một tên bắt đầu bằng chữ hoa có thể được dùng từ các gói khác, như @sec:gop-packages-output giải thích.

Hàm này không giữ đơn vị nào. Các đối số của nó tính bằng mét và mét trên giây bình phương chỉ vì lời chú thích nói vậy, và nơi gọi hàm phải đồng ý. Phần cuối của mục này để trình biên dịch buộc phải tuân theo một thỏa thuận như thế.

## Vòng lặp Euler

Một lần thả từ trạng thái nghỉ có công thức, nhưng một lần thả có không khí, một con lắc ở góc lớn hay một hành tinh có hai mặt trời thì không. Với những trường hợp đó ta tính chuyển động từng bước theo thời gian. Viết chuyển động rơi thành hai phương trình bậc nhất, $\mathrm{d}y/\mathrm{d}t = v$ và $\mathrm{d}v/\mathrm{d}t = -g$. Phương pháp Euler (@eq:fod-euler) đẩy mỗi phương trình tới trước một **bước thời gian** $\Delta t$, với tốc độ biến thiên lấy ở đầu bước:
$$ t_{n+1} = t_n + \Delta t , \qquad y_{n+1} = y_n + v_n\,\Delta t , \qquad v_{n+1} = v_n - g\,\Delta t . $$ {#eq:gop-euler}
Chương 12 của Tập F3 gọi bước là $h$. Ở đây $h$ là độ cao, nên bước là $\Delta t$. Vòng lặp của hàm `Land` trong `examples/F5/fall` thực hiện @eq:gop-euler:

```go file=examples/F5/fall/fall.go region=euler
t, y, v := 0.0, h, 0.0
for {
    next := y + v*dt // the old velocity moves the ball
    if next <= 0 {
        return t - y/v // the ground is reached inside this step
    }
    t, y, v = t+dt, next, v-g*dt
}
```

Dòng `for {` bắt đầu một vòng lặp tự nó không có điểm kết thúc, và lệnh `return` bên trong kết thúc cả vòng lặp lẫn hàm. Dòng `t, y, v = t+dt, next, v-g*dt` gán ba biến cùng lúc. Go tính cả ba vế phải trước, với các giá trị cũ, rồi mới lưu chúng. Vì thế vận tốc cũ làm quả bóng dịch chuyển, như @eq:gop-euler nói. Hai dòng riêng, `v = v - g*dt` rồi `y = y + v*dt`, sẽ dịch chuyển quả bóng bằng vận tốc mới. Đó là một phương pháp khác, và nửa sau của chương dùng một phép kiểm thử để phân biệt hai phương pháp.

Trong một bước, quả bóng chuyển động với vận tốc không đổi $v_n$, nên quỹ đạo của nó là một đường gấp khúc. Khi độ cao tiếp theo xuống dưới không, quả bóng chạm đất bên trong bước đó, tại $t_n + y_n/\lvert v_n \rvert = t_n - y_n/v_n$. Hàm trả về thời điểm đó.

## Quả bóng tính theo bước chạm đất ở đâu

Vòng lặp đủ đơn giản để giải bằng tay. Vận tốc mất $g\,\Delta t$ sau mỗi bước, nên $v_n = -g t_n$. Độ cao mất $g\,\Delta t^2$ nhân với $0 + 1 + \dots + (n - 1) = n(n - 1)/2$, cho $y_n = h - g t_n (t_n - \Delta t)/2$. Biến đổi thành bình phương đủ,
$$ y_n = h + \frac{g\,\Delta t^2}{8} - \frac{g}{2}\left(t_n - \frac{\Delta t}{2}\right)^2 . $$ {#eq:gop-euler-path}
Quỹ đạo chính xác là $y = h - g t^2/2$. Vậy các độ cao tính theo bước nằm trên parabol chính xác bị dời muộn đi $\Delta t/2$ và nâng cao thêm $g\,\Delta t^2/8$. Quả bóng của các bước chạm đất muộn, khoảng nửa bước. @fig:gop-euler-steps cho thấy các bước so với chuyển động rơi chính xác khi bước dài, lúc độ trễ hiện rõ.

::: figure fig:gop-euler-steps {fig=f5-01-euler-steps width=1 interactive=gop-euler-fall}
Phương pháp Euler cho một quả bóng thả từ 20 m với bước $\Delta t = 0{,}25$ s. (a) Độ cao theo thời gian. Parabol chính xác (màu nhấn) chạm đất tại 2,020 s. Các chấm là độ cao của các bước, nối bằng các đoạn thẳng mà dọc theo đó quả bóng chuyển động với vận tốc ở đầu mỗi bước. Đường gấp khúc chạm đất tại 2,145 s, muộn hơn 0,125 s, hơn nửa bước một chút. (b) Vận tốc của các bước theo thời gian, một bậc thang từ 0 xuống $-19{,}6$ m/s, so với đường chính xác $v = -gt$, mà nó đi theo chậm một bước.
:::

::: example ex:gop-euler-landing (Thời điểm chạm đất của chuyển động rơi tính theo bước)
Dùng @eq:gop-euler với $h = \qty{20}{m}$, $g = \const{g_n}$ và $\Delta t = \qty{0.1}{s}$. Tìm thời điểm các bước chạm đất và so sánh với thời gian chính xác.

*Bước cuối cùng ở trên mặt đất.* @eq:gop-euler-path bằng không gần $t_n = 2{,}07$ s, nên thời điểm lưới cuối cùng ở trên mặt đất là $t_{20} = \qty{2.0}{s}$. Tại đó $y_{20} = 20 - 9{,}80665 \times 2{,}0 \times 1{,}9/2 = \qty{1.367365}{m}$ và $v_{20} = -9{,}80665 \times 2{,}0 = \qty{-19.6133}{m/s}$. Độ cao tiếp theo, $y_{20} + v_{20}\,\Delta t = \qty{-0.593965}{m}$, nằm dưới mặt đất.

*Thời điểm chạm đất.* $t_{20} - y_{20}/v_{20} = 2{,}0 + 1{,}367365/19{,}6133 = \qty{2.069716}{s}$. Hàm `Land` trả về đúng giá trị đó.

*So sánh.* Thời gian chính xác là $T = \qty{2.019620}{s}$ (@ex:gop-drop). Các bước chạm đất muộn $\qty{0.050096}{s}$, tức là $0{,}500962\,\Delta t$. Đó là nửa bước, như @eq:gop-euler-path dự đoán.
:::

## Slice

Một mô hình thường cần cả quỹ đạo, không chỉ thời điểm chạm đất. Go giữ một dãy giá trị trong một slice, viết là `[]T` cho một slice các giá trị kiểu `T`. Hàm `Path` của cùng gói trả về các trạng thái của các bước dưới dạng một slice các `State`, một kiểu có ba trường `T`, `Y` và `V`:

```go file=examples/F5/fall/fall.go region=path
// Path returns the Euler states from the drop to the first state
// at or below the ground.
func Path(h, g, dt float64) ([]State, error) {
    if dt <= 0 {
        return nil, ErrStep
    }
    if h < 0 {
        return nil, ErrHeight
    }
    s := []State{{0, h, 0}}
    for s[len(s)-1].Y > 0 {
        p := s[len(s)-1]
        s = append(s, State{p.T + dt, p.Y + p.V*dt, p.V - g*dt})
    }
    return s, nil
}
```

Slice bắt đầu với một trạng thái, lúc thả ở trạng thái nghỉ. Hàm `len` cho độ dài của nó, nên `s[len(s)-1]` là trạng thái cuối. Hàm `append` thêm một trạng thái vào cuối và trả về slice dài hơn. Vòng lặp dừng ở trạng thái đầu tiên nằm tại hoặc dưới mặt đất. Với $h = 20$ m và $\Delta t = 0{,}1$ s, slice chứa 22 trạng thái, từ $t = 0$ tới $t = 2{,}1$ s. Hai dòng `if` ở đầu từ chối một bước không dương và một độ cao âm. @sec:gop-packages-output giải thích chúng trả về gì.

## Kiểu mang đơn vị

Lỗi của tàu Mars Climate Orbiter là một số theo đơn vị này bị đọc thành một số theo đơn vị khác. Với máy tính, cả hai đều là `float64`. Go cho phép ta gán cho các số như vậy những kiểu khác nhau, mỗi kiểu là một kiểu định nghĩa có tên riêng:

```go file=examples/F5/units/units.go region=types
// NewtonSecond is an impulse in N s.
type NewtonSecond float64

// PoundForceSecond is an impulse in lbf s.
type PoundForceSecond float64

// NewtonsPerPoundForce is exact: 0.45359237 × 9.80665.
const NewtonsPerPoundForce = 4.4482216152605

// NewtonSeconds converts an impulse in lbf s to N s.
func (p PoundForceSecond) NewtonSeconds() NewtonSecond {
    return NewtonSecond(float64(p) * NewtonsPerPoundForce)
}
```

Cả hai kiểu đều chứa một `float64`, nhưng trình biên dịch coi chúng là khác nhau. Với `a` kiểu `NewtonSecond` và `b` kiểu `PoundForceSecond`, dòng `a + b` làm dừng quá trình biên dịch với thông báo `invalid operation: a + b (mismatched types units.NewtonSecond and units.PoundForceSecond)`. Cách duy nhất để trộn chúng là qua phép đổi. `NewtonSeconds` là một phương thức: một hàm gắn với một kiểu, được gọi dưới dạng `b.NewtonSeconds()`. Hệ số là chính xác, vì pound được định nghĩa là 0,45359237 kg và pound-lực là trọng lượng của một pound trong trường chuẩn $g_\mathrm{n}$.

::: example ex:gop-impulse (Một lần đốt theo hai đơn vị)
Giả sử một lần đốt nhỏ của các động cơ cho xung lượng $J = 10$ lbf s. (Giá trị này được đặt ra cho ví dụ; báo cáo của hội đồng cho hệ số, không cho các lần đốt [@mcomib1999].) Tìm $J$ theo niutơn giây, và sai số của một chương trình đọc số 10 thành niutơn giây.

*Đổi đơn vị.* $J = 10 \times 4{,}4482216 = \qty{44.482216}{N s}$.

*Đọc nhầm.* Chương trình lấy $J = \qty{10}{N s}$, thiếu $\qty{34.482216}{N s}$. Nó chỉ thấy $10/44{,}482216 = 0{,}2248$ xung lượng thật, nên mọi độ biến thiên vận tốc nó tính từ các lần đốt đều nhỏ đi 4,448 lần.

*Với các kiểu.* Con số lấy từ tệp sẽ đến dưới dạng một `PoundForceSecond`. Truyền nó vào chỗ cần một `NewtonSecond` sẽ không biên dịch được, và cách duy nhất để đi qua là `NewtonSeconds`, hàm nhân với hệ số.
:::

::: figure fig:gop-units {fig=f5-01-units width=1}
Một xung lượng theo hai đơn vị. Thanh trên là một xung lượng 1 lbf s, dài tới 4,448 trên thang niutơn giây bên dưới và tới 1 trên thang pound-lực giây bên trên. Thanh dưới là thứ một chương trình vẽ ra khi nó đọc số 1 thành niutơn giây: một thanh 1 N s, bằng 0,225 xung lượng thật.
:::

Một kiểu định nghĩa là một hàng rào rẻ tiền, và nó không che được mọi trường hợp. Trình biên dịch không biết gì về mét, nên `NewtonSecond(3.0)` được chấp nhận dù `3.0` có nghĩa gì. Các kiểu canh giữ ranh giới giữa các phần của chương trình, nơi các con số được trao tay. Bên trong một hàm, các chú thích và các phép kiểm thử phải làm việc đó.

::: check chk:gop-types
1. Tính bằng tay theo @eq:gop-euler cho $h = 20$ m và $\Delta t = 0{,}5$ s. Cho $y_n$ và $v_n$ với $n = 0$ tới 3, và kiểm tra $y_3$ với @eq:gop-euler-path.
2. Một vòng lặp viết `v = v - g*dt` trước `y = y + v*dt`. Vận tốc nào làm quả bóng dịch chuyển?
3. Một xung lượng được cho là 3,0 lbf s. Nó bằng bao nhiêu N s? Viết biểu thức Go đổi nó, biết `j := units.PoundForceSecond(3.0)`.
:::

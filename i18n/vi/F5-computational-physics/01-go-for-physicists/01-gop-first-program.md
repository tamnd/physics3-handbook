---
title: Chương trình đầu tiên
source: content/F5-computational-physics/01-go-for-physicists/01-gop-first-program.md
source_hash: "27fa6e25"
translator: agent
reviewed_by: ""
---

Nhà vật lí viết chương trình để có một con số mà bút chì không với tới. Khi đó chương trình trở thành một dụng cụ đo, và nó có thể sai theo những cách một dụng cụ đo có thể sai. Nó có thể bị lệch không, sai thang chia, hoặc có một lỗi chỉ lộ ra trong một khoảng giá trị nào đó. Vì vậy chương trình đầu tiên của cuốn sách là một chương trình mà ta đã biết trước đáp số.

## Vì sao chọn Go

Go được thiết kế ở Google từ năm 2007 và phát hành năm 2009, cho các chương trình lớn do nhiều người cùng viết [@donovan2015]. Bốn đặc điểm của nó hợp với nhà vật lí. Một chương trình Go được biên dịch ra mã máy, nên một vòng lặp qua một triệu bước chỉ mất vài mili giây. Mỗi biến có một kiểu mà trình biên dịch kiểm tra trước khi chương trình chạy. Ngữ pháp đủ nhỏ để học trong một tuần. Và các công cụ đi kèm sẵn: `go run` biên dịch rồi chạy, `go test` chạy các phép kiểm thử, còn `gofmt` sắp xếp cách trình bày, để mọi tệp Go trông giống nhau.

Python là lựa chọn phổ biến còn lại cho vật lí, với các thư viện cho mảng và đồ thị. Đó là một công cụ tốt, và sách của Newman dạy vật lí tính toán bằng nó [@newman2013]. Các vòng lặp của nó chậm, trừ khi được viết thành phép toán trên cả mảng, và nó chỉ phát hiện một kiểu sai khi dòng lệnh đó chạy. Cuốn sách này dùng Go cho các mô hình và Python cho một số hình vẽ. Mọi chương trình của cuốn sách nằm trong thư mục `examples/` của bộ sách, và mỗi chương trình đều có các phép kiểm thử của nó.

## Thời gian và tốc độ rơi

Một quả bóng được thả từ trạng thái nghỉ qua độ cao $h$, không có không khí, chạm đất sau thời gian $T$ với tốc độ $v$:
$$ T = \sqrt{\frac{2h}{g}} , \qquad v = \sqrt{2 g h} . $$ {#eq:gop-fall}
Cả hai suy ra từ các phương trình rơi tự do (@eq:free-fall-equations) với $v_{0y} = 0$ và $y - y_0 = -h$. Đây là một chương trình tính chúng cho một lần thả từ độ cao 20 m:

```go file=examples/F5/drop/drop.go region=drop
package main

import (
    "fmt"
    "math"
)

func main() {
    h := 20.0    // the height of the drop, m
    g := 9.80665 // the standard acceleration of free fall, m/s²
    t := math.Sqrt(2 * h / g)
    v := math.Sqrt(2 * g * h)
    fmt.Printf("time %.3f s, speed %.2f m/s\n", t, v)
}
```

Lưu nó thành `drop.go` và gõ `go run drop.go`. Chương trình in ra `time 2.020 s, speed 19.81 m/s`.

Mỗi dòng có một việc. Một chương trình chạy được bắt đầu trong gói `main`, tại hàm `main`. Dòng `import` đưa vào hai gói của thư viện chuẩn: `fmt` cho đầu ra có định dạng và `math` cho căn bậc hai. Dấu `:=` khai báo một biến mới và gán cho nó kiểu của giá trị bên phải. Giá trị `20.0` có dấu chấm thập phân, nên `h` là một `float64`, một số có khoảng 16 chữ số có nghĩa (Chương 2 xem bên trong nó). Mã định dạng `%.3f` của `Printf` in một số với ba chữ số sau dấu chấm, và `\n` kết thúc dòng.

Chương trình giữ mọi chữ số của `t` và `v` và chỉ làm tròn khi in chúng. Đó là quy tắc không làm tròn các kết quả trung gian, mà Tập F2 nêu cho mọi phép tính. Ở đây quy tắc ấy không tốn gì, vì `float64` mang mọi chữ số ta có thể cần.

::: example ex:gop-drop (Một lần thả từ 20 m)
Tìm thời gian và tốc độ của một quả bóng được thả qua 20 m, với $g = \const{g_n}$. Kiểm tra dòng mà chương trình in ra.

*Thời gian.* $2h/g = 40/9{,}80665 = 4{,}078865\ \mathrm{s^2}$, nên $T = \sqrt{4{,}078865}\ \mathrm{s} = \qty{2.019620}{s}$.

*Tốc độ.* $2gh = 392{,}266\ \mathrm{m^2/s^2}$, nên $v = \qty{19.805706}{m/s}$.

*Kiểm tra.* Một vật tăng tốc độ với tốc độ biến thiên $g$ trong thời gian $T$ có $v = gT$, và $9{,}80665 \times 2{,}019620 = 19{,}8057$. Chương trình làm tròn $T$ đến ba chữ số thập phân, 2,020 s, và $v$ đến hai chữ số, 19,81 m/s. Cả hai khớp với phép tính tay.
:::

@fig:gop-fall vẽ độ cao và tốc độ trong khi rơi. Chương trình mới chỉ tính hai điểm cuối của các đường này. Phần còn lại của chương tính chính các đường đó, từng bước một.

::: figure fig:gop-fall {fig=f5-01-fall width=1}
Một quả bóng thả từ 20 m, không có không khí. (a) Độ cao theo thời gian, một parabol từ 20 m lúc đứng yên tới mặt đất tại 2,020 s. (b) Tốc độ theo thời gian, một đường thẳng từ 0 tới 19,81 m/s lúc chạm đất. Các chấm đánh dấu hai con số mà chương trình đầu tiên in ra.
:::

## Lỗi biên dịch là một món quà

Đổi dòng đầu tiên của `main` thành `h := 20`, không có dấu chấm thập phân. Bây giờ `h` là một `int`, một số nguyên, và trình biên dịch dừng lại với thông báo `invalid operation: 2 * h / g (mismatched types int and float64)`. Go không trộn một số nguyên và một số dấu phẩy động trong cùng một phép toán nếu không được bảo. Cách sửa là viết `20.0`, hoặc `float64(h)` ở chỗ muốn đổi kiểu.

Một thông báo như vậy có thể khiến ta thấy phiền. Nhưng một lỗi do trình biên dịch tìm ra chỉ tốn một phút, còn cùng lỗi đó tìm ra qua một đáp số sai thì tốn một ngày. Một ngôn ngữ âm thầm đổi số nguyên sẽ chạy được, và ở đây nó cho đúng con số. Trong các trường hợp khác, chẳng hạn `1 / 2` giữa các số nguyên, kết quả âm thầm là 0. Phần còn lại của chương thêm các phép kiểm tra cùng loại, từ các kiểu mang đơn vị tới các phép kiểm thử chạy sau mỗi lần sửa. @fig:gop-loop cho thấy chỗ của từng phép kiểm tra trong vòng làm việc với một chương trình.

::: figure fig:gop-loop {fig=f5-01-loop width=1}
Vòng làm việc với một chương trình: sửa, biên dịch, chạy, kiểm thử, rồi quay lại sửa. Dưới mỗi giai đoạn là loại lỗi mà nó chặn được. Trình biên dịch chặn một kiểu sai, một lần chạy chặn một sự cố sập chương trình, và một phép kiểm thử chặn một con số sai. Một mũi tên nét đứt rời vòng lặp đi tới các kết quả, đường đi của một lỗi lọt qua cả ba phép kiểm tra.
:::

::: check chk:gop-first
1. Đổi `h` trong chương trình thành 5 m. Nó in ra gì?
2. `%.2f` in ra gì cho số 19,805706? Còn `%.4f`?
3. Trong Go, `7 / 2` giữa các số nguyên cho 3. Còn `7.0 / 2` cho gì, và vì sao?
:::

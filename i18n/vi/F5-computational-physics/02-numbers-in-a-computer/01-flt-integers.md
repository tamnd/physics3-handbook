---
title: Số nguyên
source: content/F5-computational-physics/02-numbers-in-a-computer/01-flt-integers.md
source_hash: "ede8b930"
translator: agent
reviewed_by: ""
---

Máy tính lưu mọi số dưới dạng một dãy bit, mỗi bit là 0 hoặc 1. Số nguyên là trường hợp dễ. Các quy tắc là chính xác, và điều duy nhất có thể hỏng là số đó không vừa.

## Hệ nhị phân

Một số nguyên trong hệ nhị phân là một tổng các lũy thừa của 2, giống như một số thập phân là một tổng các lũy thừa của 10. Vậy $13 = 8 + 4 + 1 = 1101_2$, và một dãy $n$ bit chứa $2^n$ số từ 0 đến $2^n - 1$. Go đặt tên các kiểu số nguyên theo kích thước. Một `uint8` có 8 bit và chứa từ 0 đến 255. Một `int64` có 64 bit và chứa các số có dấu từ $-2^{63}$ đến $2^{63} - 1$, khoảng $\pm 9{,}22 \times 10^{18}$. Kiểu `int` có 64 bit trên các máy mà cuốn sách này dùng.

Các kiểu có dấu dùng *mã bù hai*. Một mẫu bit có bit đầu là 0 biểu diễn đúng số mà nó ghi. Một mẫu bit có bit đầu là 1 biểu diễn số đó trừ $2^n$. Bốn bit chứa từ $-8$ đến 7. Mẫu 0111 là 7, còn 1000 là $8 - 16 = -8$. Hình (a) của @fig:flt-wrap đặt mười sáu mẫu bit quanh một vòng tròn. Với quy tắc này, máy cộng số có dấu và số không dấu bằng cùng một mạch, và bỏ mọi số nhớ tràn ra khỏi bit cuối.

## Tràn số và quay vòng

Việc bỏ số nhớ có cái giá của nó. Cộng 1 vào số `int16` lớn nhất, 32767:

```go file=examples/F5/floats/floats_test.go region=wrap
func Example_wrap() {
    var n int16 = math.MaxInt16 // 32767
    n++                         // no error: the count wraps
    fmt.Println(n)
    // Output:
    // -32768
}
```

Mẫu 0111 1111 1111 1111 trở thành 1000 0000 0000 0000, nghĩa là $-32768$. Go không báo lỗi và không cảnh báo. Đặc tả của ngôn ngữ nói rằng số nguyên có dấu quay vòng, nên số đếm nhảy từ đỉnh của khoảng xuống đáy (@fig:flt-wrap, b). Công cụ kiểm thử chạy hàm `Example_wrap` và kiểm tra rằng nó in ra dòng ở sau `Output:`. Mỗi đoạn mã có in ra của chương này đều là một phép kiểm thử như thế. Hằng số được xét chặt hơn: `var n int16 = 32768` không biên dịch được, vì trình biên dịch thấy hằng số bị tràn.

::: figure fig:flt-wrap {fig=f5-02-wrap width=1}
(a) Mười sáu mẫu bit của một số nguyên có dấu 4 bit quanh một vòng tròn, theo mã bù hai. Cộng 1 dịch đi một chỗ theo chiều kim đồng hồ. Từ 7, mẫu 0111, nó dịch sang 1000, nghĩa là $-8$. (b) Một bộ đếm kiểu `int16` bắt đầu từ 0 và cộng 1 ở mỗi bước. Nó tăng tới 32767, quay vòng về $-32768$ ở số đếm 32768, rồi lại tăng. Nó quay vòng lần nữa ở 98304.
:::

Quay vòng hiếm gặp trong một mô hình vật lí nhưng hay gặp trong đồng hồ của nó. Một số đếm giây từ năm 1970 trong một số nguyên có dấu 32 bit vượt $2^{31} - 1$ sau 68,05 năm, vào ngày 19 tháng 1 năm 2038. Go giữ khoảng thời gian trong một `int64` tính bằng nanô giây, đủ dùng 292 năm. Một số đếm là an toàn khi giá trị lớn nhất nó có thể đạt tới nằm xa dưới cuối khoảng của nó. Đó là điều cần kiểm tra, không phải điều cứ thế mà giả định.

## Ariane 501

Ngày 4 tháng 6 năm 1996, tên lửa Ariane 5 đầu tiên rời Kourou ở Guyane thuộc Pháp. Khoảng 37 giây sau khi cất cánh, nó lệch khỏi đường bay, và hai giây sau thì vỡ tan [@lions1996]. Hội đồng điều tra lần ra lỗi nằm ở phần mềm của hai hệ quy chiếu quán tính. Một thủ tục đổi một số dấu phẩy động 64 bit, độ lệch ngang, sang một số nguyên có dấu 16 bit. Giá trị đó lớn hơn 32767 rất nhiều. Phép đổi không được bảo vệ, nên bộ xử lý báo lỗi toán hạng và hệ thống tắt. Hệ thống dự phòng đã tắt sớm hơn 72 ms vì cùng lí do. Không còn số liệu đúng về tư thế. Máy tính chính đọc một mẫu bit chẩn đoán như thể số liệu bay và xoay các vòi phun tới giới hạn. Tên lửa quay ngang đường bay cho tới khi tải của không khí làm nó vỡ.

Thủ tục đó lấy từ Ariane 4, nơi tốc độ ngang luôn đủ nhỏ để vừa. Ariane 5 bay theo một đường nhanh hơn, và khoảng giá trị không được kiểm tra lại cho nó. Sau khi cất cánh, thủ tục ấy không còn tác dụng gì; nó chạy khoảng 40 giây bay chỉ vì Ariane 4 từng cần như thế. Go xử lí một phép đổi như vậy lặng lẽ hơn tên lửa. Đặc tả của nó nói rằng đổi một `float64` nằm ngoài khoảng của kiểu số nguyên cho một kết quả phụ thuộc vào máy, không có lỗi nào. Vậy chương trình phải tự kiểm tra khoảng giá trị:

```go file=examples/F5/floats/floats.go region=toint16
// ErrRange reports a value that does not fit the target type.
var ErrRange = errors.New("floats: value out of range")

// ToInt16 converts x to an int16, dropping the fraction, and refuses
// a value that int16 cannot hold.
func ToInt16(x float64) (int16, error) {
    if math.IsNaN(x) || x <= math.MinInt16-1 || x >= math.MaxInt16+1 {
        return 0, ErrRange
    }
    return int16(x), nil
}
```

Phép đổi `int16(x)` bỏ phần lẻ, nên 32767,9 cho 32767 và $-32768{,}5$ cho $-32768$. Vì vậy các giới hạn là $-32769$ và 32768, không tính hai giá trị đó. `NaN`, giá trị của một kết quả không xác định gặp ở @sec:flt-floats, thua mọi phép so sánh, nên nó cần một phép kiểm tra riêng. Phép kiểm thử `TestToInt16` kiểm tra năm trường hợp, hai ở trong và ba ở ngoài. Một phép kiểm tra như vậy tốn vài phép so sánh. Những người thiết kế Ariane đã để một số phép đổi như thế không được bảo vệ để giữ tải của bộ xử lý thấp. Họ dựa vào Ariane 4 mà cho rằng các giá trị đó không thể lớn như vậy.

::: check chk:flt-integers
1. Viết 200 trong hệ nhị phân. Những kiểu số nguyên không dấu nào chứa được nó, và một `int8` đọc mẫu 8 bit của nó thành số nào?
2. Một chương trình đếm các mẫu của một cảm biến ở 1000 Hz trong một `int32`. Sau bao lâu thì số đếm quay vòng?
3. Vì sao `ToInt16` từ chối 32768 mà chấp nhận 32767,9?
:::

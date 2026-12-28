---
title: "Thí nghiệm: chiếc điện thoại đã đi bao xa?"
source: content/F5-computational-physics/05-integration/06-qdr-phone-lab.md
source_hash: "8620952f"
translator: agent
reviewed_by: ""
---

Trong bài thí nghiệm ở @sec:drv-phone-lab, một ngón tay đẩy chiếc điện thoại trên mặt bàn, và gia tốc kế của nó ghi lại cú đẩy, quá trình trượt và lúc dừng. Bài đó tìm tốc độ lúc bắt đầu trượt từ lực ma sát. Nó không cho biết điện thoại đã đi bao xa trong lúc bị đẩy. Bài thí nghiệm này lấy tích phân toàn bộ bản ghi hai lần. Nó trả lời câu hỏi của chương: chiếc điện thoại đã đi bao xa, chỉ theo gia tốc kế của chính nó?

::: lab lab:qdr-phone-push (Quãng đường của một chiếc điện thoại bị đẩy) {kind=home kit=phone}
*Mục tiêu.* Tìm quãng đường mà chiếc điện thoại đi được trong và sau một cú đẩy, từ bản ghi gia tốc của chính nó, kèm theo độ bất định. So sánh với quãng đường đo bằng thước.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng miễn phí phyphox. Một mặt bàn phẳng, nhẵn, nằm ngang, dài ít nhất 1 m. Băng dính giấy, một cây bút chì, và một thước kẻ hoặc thước dây. Một máy tính để đọc tệp mà phyphox xuất ra.

*Các bước.*

1. Ghi một cú đẩy như trong bài thí nghiệm ở @sec:drv-phone-lab, hoặc dùng bản ghi của bạn từ bài đó. Giữ điện thoại đứng yên ít nhất hai giây trước cú đẩy và sau khi dừng. Đo khoảng cách từ vạch xuất phát tới chỗ dừng bằng thước.
2. Tìm các số đọc lúc đứng yên trước cú đẩy và sau khi dừng. Giá trị trung bình của chúng là độ lệch nền, còn độ lệch chuẩn của chúng là nhiễu. Chia nhiễu cho căn bậc hai của số lượng các số đọc đó để được độ bất định của độ lệch nền.
3. Trừ độ lệch nền khỏi mọi số đọc.
4. Lấy số đọc đứng yên cuối cùng trước cú đẩy và số đọc đứng yên đầu tiên sau khi dừng. Giữa hai số đọc đó, lấy tích phân các số đọc một lần theo @eq:qdr-running để được vận tốc, rồi thêm một lần nữa để được vị trí.
5. Kiểm tra rằng vận tốc ở cuối bằng 0 trong phạm vi độ bất định của nó. So sánh vị trí ở cuối với số đo bằng thước.
6. Làm lại khi để nguyên độ lệch nền, và khi lấy tích phân trên toàn bộ bản ghi, để thấy mỗi lựa chọn phải trả giá bao nhiêu.

::: safety
Đẩy điện thoại dọc theo giữa mặt bàn, không bao giờ đẩy về phía mép bàn. Đặt một quyển sách hoặc một cái gối ở đầu kia, phòng khi nó trượt quá xa. Dùng một mặt bàn không có đồ vật rời hay đồ uống. Nếu điện thoại có mặt lưng bằng kính, một chiếc ốp sẽ bảo vệ nó khỏi trầy xước.
:::
:::

## Bản ghi

*Số đọc mô phỏng.* Các con số trong mục này là số đọc mô phỏng, không phải kết quả đo. Chúng lấy từ bộ dữ liệu `phone-push`, cùng bản ghi mô phỏng như ở @sec:drv-phone-lab. Hãy tự làm thí nghiệm và dùng các con số của chính bạn.

Điện thoại đứng yên trước 0,95 s và sau 1,70 s. Phép thử dưới đây lấy 325 số đọc ngoài khoảng đó làm các số đọc lúc đứng yên. Nó lấy tích phân bản ghi hai lần theo ba cách:

```go file=examples/F5/quad/quad_test.go region=phoneexample
func Example_phonePush() {
    a, err := readPush("../../../data/F5/phone-push/extract/push.csv")
    if err != nil {
        fmt.Println(err)
        return
    }
    const dt = 0.01
    // the phone is at rest before 0.95 s and after 1.70 s
    var rest []float64
    for i, v := range a {
        if i < 95 || i >= 170 {
            rest = append(rest, v)
        }
    }
    n := float64(len(rest))
    off := 0.0
    for _, v := range rest {
        off += v
    }
    off /= n
    ss := 0.0
    for _, v := range rest {
        ss += (v - off) * (v - off)
    }
    sigma := math.Sqrt(ss / (n - 1))
    fmt.Printf("%d quiet readings: offset %.5f m/s², noise %.4f m/s², u(offset) %.5f m/s²\n",
        len(rest), off, sigma, sigma/math.Sqrt(n))
    // twice over the whole record, without and with the offset
    raw := Running(Running(a, dt), dt)
    b := make([]float64, len(a))
    for i := range a {
        b[i] = a[i] - off
    }
    v := Running(b, dt)
    x := Running(v, dt)
    fmt.Printf("whole record, raw:       x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", raw[170], raw[399])
    fmt.Printf("whole record, corrected: x(1.70 s) = %.4f m, x(3.99 s) = %.4f m\n", x[170], x[399])
    // only the window of the motion, from rest to rest
    vw := Running(b[95:171], dt)
    xw := Running(vw, dt)
    T := 0.75
    ux := math.Hypot(sigma/math.Sqrt(n)*T*T/2, sigma*math.Sqrt(dt*T*T*T/3))
    fmt.Printf("window 0.95 s to 1.70 s: v = %.4f m/s at the end, x = %.4f m, u(x) = %.4f m\n",
        vw[len(vw)-1], xw[len(xw)-1], ux)
    // Output:
    // 325 quiet readings: offset 0.01626 m/s², noise 0.0314 m/s², u(offset) 0.00174 m/s²
    // whole record, raw:       x(1.70 s) = 0.3822 m, x(3.99 s) = 0.4860 m
    // whole record, corrected: x(1.70 s) = 0.3587 m, x(3.99 s) = 0.3565 m
    // window 0.95 s to 1.70 s: v = 0.0022 m/s at the end, x = 0.3627 m, u(x) = 0.0013 m
}
```

Các số đọc lúc đứng yên cho độ lệch nền $\hat b = 0{,}01626$ m/s², nhiễu $\sigma = 0{,}0314$ m/s², và $u(\hat b) = 0{,}0314/\sqrt{325} = 0{,}00174$ m/s².

## Ba tích phân

@fig:qdr-lab vẽ ba kết quả. Nếu để nguyên, độ lệch nền cộng thêm $\hat b t^2/2$ vào vị trí. Trên toàn bộ bản ghi, từ 0 tới 3,99 s, vị trí thô đạt 0,486 m, nhiều hơn số đo bằng thước một phần ba. Tại 1,70 s, khi điện thoại đã dừng, nó là 0,382 m. Giá trị đó lớn hơn tích phân đã hiệu chỉnh ở dưới 0,0235 m, và độ lệch nền giải thích toàn bộ phần chênh: $0{,}01626 \times 1{,}70^2/2 = 0{,}0235$ m.

Khi đã trừ độ lệch nền, vị trí tại 1,70 s là 0,3587 m. Sau khi dừng, nó trôi ngược lại 2 mm, còn 0,3565 m tại 3,99 s. Hai sai số đã bị lấy tích phân một cách không cần thiết. Trước 0,95 s, ta biết điện thoại đứng yên, vậy mà nhiễu của các số đọc đó vẫn đi vào vận tốc. Sau 1,70 s cũng vậy, và độ lệch nền còn dư còn góp thêm độ trôi của nó.

Tích phân thứ ba chỉ dùng khoảng từ 0,95 s tới 1,70 s, từ lúc đứng yên tới lúc đứng yên. Nó cho

$$ x = 0.3627\ \mathrm{m}. $$

::: figure fig:qdr-lab {fig=f5-05-lab width=1}
Số đọc mô phỏng của một chiếc điện thoại bị đẩy trên mặt bàn, lấy từ bộ dữ liệu phone-push, được lấy tích phân hai lần bằng quy tắc hình thang. (a) Gia tốc sau khi trừ độ lệch nền 0,0163 m/s². (b) Vận tốc trên toàn bộ bản ghi, khi để nguyên độ lệch nền (màu xám) và khi đã trừ nó (màu đen). (c) Vị trí, tính theo hai cách như trên, và chỉ từ khoảng giữa 0,95 s và 1,70 s (đường có màu). Vạch ở bên phải đánh dấu số đo bằng thước, $0{,}363 \pm 0{,}002$ m.
:::

## Độ bất định

Khoảng tích phân kéo dài $T = 0{,}75$ s. Có hai sai số đi tới vị trí, và chúng độc lập với nhau. Độ lệch nền được đo từ các số đọc ngoài khoảng, còn nhiễu đến từ các số đọc trong khoảng.

- Theo @eq:qdr-offset-drift, độ lệch nền còn dư cho $u(\hat b)\,T^2/2 = 0{,}00174 \times 0{,}75^2/2 = 0{,}00049$ m.
- Theo @eq:qdr-noise-x, nhiễu cho $\sigma\sqrt{\Delta t\,T^3/3} = 0{,}0314 \times \sqrt{0{,}01 \times 0{,}75^3/3} = 0{,}00118$ m.

Cộng bình phương, chúng cho $u(x) = 0{,}0013$ m. Sai số của chính quy tắc còn nhỏ hơn. Chỗ tệ nhất là lúc dừng, khi gia tốc nhảy 2,45 m/s² trong một bước. Điều đó gây sai số vận tốc tối đa bằng nửa bước nhảy nhân với $\Delta t$, tức là 0,012 m/s, trong 0,075 s còn lại của khoảng. Ở vị trí, sai số này tối đa là 0,0009 m, và nhỏ hơn nhiều khi bước nhảy rơi gần giữa bước.

Vậy gia tốc kế cho $x = 0{,}3627 \pm 0{,}0013$ m, còn thước cho $0{,}363 \pm 0{,}002$ m. Hai giá trị chênh nhau 0,0003 m, so với độ bất định chuẩn tổng hợp 0,0024 m. Chúng phù hợp với nhau.

## Kiểm tra bên trong bản ghi

Vận tốc ở cuối khoảng phải bằng 0. Nó là 0,0022 m/s. Theo @eq:qdr-noise-v, nhiễu cho $\sigma\sqrt{\Delta t\,T} = 0{,}0027$ m/s, còn độ lệch nền còn dư cho $u(\hat b)\,T = 0{,}0013$ m/s. Gộp lại là 0,0030 m/s, nên 0,0022 m/s nằm trong phạm vi một độ bất định chuẩn.

Bài thí nghiệm ở @sec:drv-phone-lab tìm được tốc độ $1{,}140 \pm 0{,}010$ m/s tại 1,16 s, từ lực ma sát. Tích phân cho 1,138 m/s tại đó, nằm trong khoảng ấy. Bài đó cũng tìm được rằng điện thoại đi được $0{,}098 \pm 0{,}005$ m trước 1,16 s, bằng hiệu giữa số đo bằng thước và quãng trượt. Tích phân cho 0,095 m tới 1,16 s, nằm trong độ bất định đó. Hai bài thí nghiệm dùng cùng một bản ghi theo những cách khác nhau, và chúng phù hợp với nhau.

Bản ghi của bạn sẽ khác. Một độ nghiêng 1° thêm $g\sin 1° = 0{,}17$ m/s² dọc theo mặt dốc, gấp mười lần độ lệch nền ở đây. Hãy đo độ lệch nền khi điện thoại đứng yên đúng ở chỗ của nó trên mặt bàn. Một cảm biến lọc các số đọc sẽ trải lúc dừng ra trên vài số đọc, điều này ít gây hại cho tích phân hơn cho đạo hàm. Nếu vận tốc ở cuối khác xa 0, trước tiên hãy tìm xem độ lệch nền có thay đổi trong lúc đo không.

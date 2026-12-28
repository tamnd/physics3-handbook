---
title: "Thực hành: vận tốc từ một chiếc điện thoại"
source: content/F5-computational-physics/04-derivatives-and-interpolation/06-drv-phone-lab.md
source_hash: "8ad5d54c"
translator: agent
reviewed_by: ""
---

Điện thoại có một gia tốc kế, và ứng dụng miễn phí phyphox đọc nó nhiều lần mỗi giây. Đặt điện thoại lên bàn và đẩy nó một cái thật nhanh. Nó trượt đi, chậm dần vì ma sát rồi dừng lại. Bản ghi gia tốc của nó cho thấy cú đẩy, đoạn trượt và lúc dừng. Bài thực hành này lấy đạo hàm của bản ghi đó và kiểm tra @sec:drv-noisy-data trên nó. Bài này cũng tìm tốc độ của điện thoại khi nó bắt đầu trượt tự do, rồi kiểm tra lại bằng thước.

::: lab lab:drv-phone-push (Một chiếc điện thoại bị đẩy trên mặt bàn) {kind=home kit=phone}
*Mục tiêu.* Ghi gia tốc của một chiếc điện thoại bị đẩy trên mặt bàn và trượt tới khi dừng. Đo nhiễu của gia tốc kế và nhiễu của đạo hàm của gia tốc, tức là *độ giật*, ở ba bước. Tìm tốc độ của điện thoại khi bắt đầu trượt tự do, từ gia tốc hãm và thời gian trượt. So sánh quãng trượt với khoảng cách đo bằng thước.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng miễn phí phyphox. Một mặt bàn phẳng, nhẵn, nằm ngang, dài ít nhất 1 m. Băng dính giấy, một cây bút chì, và một thước kẻ hoặc thước dây. Một máy tính để đọc tệp mà phyphox xuất ra.

*Các bước.*

1. Dán một dải băng dính dọc mặt bàn, và kẻ một vạch xuất phát cắt ngang nó. Đặt điện thoại nằm phẳng trên bàn, màn hình hướng lên, cạnh dài dọc theo băng dính và mép sau nằm trên vạch xuất phát.
2. Trong phyphox, mở mục "Acceleration (without g)". Đặt tốc độ đọc 100 lần mỗi giây nếu ứng dụng cho phép. Ghi lại trục nào chạy dọc cạnh dài của điện thoại.
3. Bắt đầu ghi, và không chạm vào điện thoại trong một giây.
4. Dùng một ngón tay đẩy điện thoại dọc theo băng dính, bằng một cú đẩy ngắn và dứt khoát, rồi nhấc ngón tay ra. Để nó trượt tới khi dừng. Không chạm vào nó, và chờ thêm hai giây rồi mới dừng ghi.
5. Đánh dấu mép sau của điện thoại tại chỗ dừng, và đo khoảng cách từ vạch xuất phát tới dấu đó.
6. Xuất bản ghi thành tệp CSV, và giữ lại cột của trục dọc cạnh dài. Lặp lại thí nghiệm ba lần.

::: safety
Đẩy điện thoại dọc theo giữa mặt bàn, không bao giờ đẩy về phía mép bàn. Đặt một quyển sách hoặc một chiếc gối ở đầu bàn bên kia, phòng khi nó trượt quá xa. Dùng một mặt bàn không có đồ vật rời hay đồ uống. Nếu mặt lưng điện thoại bằng kính, hãy dùng ốp để tránh trầy xước.
:::
:::

## Bản ghi

*Số đọc mô phỏng.* Các con số trong mục này là số đọc mô phỏng, không phải kết quả đo. Chúng được tính từ một mô hình của cú đẩy, có thêm sai số ngẫu nhiên, bằng chương trình của bộ dữ liệu `phone-push`. Hãy tự làm thí nghiệm và dùng các con số của chính bạn.

Mô hình đẩy điện thoại trong 0,15 s với một gia tốc tăng lên tới 20 m/s² rồi giảm về 0. Ma sát trượt làm nó chậm dần với gia tốc $\mu g$, với $\mu = 0{,}25$. Gia tốc kế đọc sau mỗi 0,01 s trong 4 s. Mỗi số đọc có độ lệch không 0,018 m/s² và sai số ngẫu nhiên 0,030 m/s². Thước mô phỏng cho khoảng cách $0{,}363 \pm 0{,}002$ m từ vạch xuất phát tới chỗ dừng.

@fig:drv-lab (a) cho thấy phần giữa của bản ghi. Cho tới 1,02 s, các số đọc tản ra quanh một độ lệch không nhỏ. Trong lúc đẩy, chúng tăng lên tới 17,5 m/s² gần 1,08 s rồi giảm xuống. Từ 1,16 s, chúng ở quanh $-2{,}45$ m/s², tức gia tốc hãm của đoạn trượt. Giữa 1,62 s và 1,63 s, chúng nhảy trở lại độ lệch không: điện thoại đã dừng. Đoạn kiểm thử dưới đây đọc bản ghi và làm các phép phân tích của mục này:

```go file=examples/F5/diff/phone_test.go region=phoneexample
func Example_phonePush() {
    a, err := readPush("../../../data/F5/phone-push/extract/push.csv")
    if err != nil {
        fmt.Println(err)
        return
    }
    const dt = 0.01
    // the phone is at rest before 0.95 s and after 1.70 s
    quiet := func(i int) bool { return i < 95 || i >= 170 }
    var rest []float64
    for i, v := range a {
        if quiet(i) {
            rest = append(rest, v)
        }
    }
    off, sigma := meanSD(rest)
    fmt.Printf("offset %.4f m/s², noise %.4f m/s²\n", off, sigma)
    for _, k := range []int{1, 4, 16} {
        h := float64(k) * dt
        jerk := func(j int) float64 { return (a[j+k] - a[j-k]) / (2 * h) }
        var noise []float64
        push, stop := 0.0, 0.0
        for j := k; j+k < len(a); j++ {
            switch {
            case quiet(j-k) && quiet(j+k) && quiet(j):
                noise = append(noise, jerk(j))
            case j < 140:
                push = max(push, jerk(j))
            default:
                stop = max(stop, jerk(j))
            }
        }
        _, sj := meanSD(noise)
        fmt.Printf("h = %.2f s: noise %.3f (predicted %.3f), push %.0f, stop %.1f m/s³\n",
            h, sj, sigma/(math.Sqrt2*h), push, stop)
    }
    // the free slide, read off the record: from 1.16 s to the last reading before the stop at 1.62 s
    dec, _ := meanSD(a[116:163])
    dec = off - dec
    tp, ts := 1.16, 1.625 // the stop lies between the readings at 1.62 s and 1.63 s
    v := dec * (ts - tp)
    fmt.Printf("deceleration %.3f m/s², speed at %.2f s %.3f m/s, slide %.3f m\n", dec, tp, v, v*(ts-tp)/2)
    // Output:
    // offset 0.0163 m/s², noise 0.0314 m/s²
    // h = 0.01 s: noise 2.140 (predicted 2.223), push 410, stop 124.9 m/s³
    // h = 0.04 s: noise 0.548 (predicted 0.556), push 218, stop 31.5 m/s³
    // h = 0.16 s: noise 0.140 (predicted 0.139), push 55, stop 7.9 m/s³
    // deceleration 2.451 m/s², speed at 1.16 s 1.140 m/s, slide 0.265 m
}
```

Các số đọc khi điện thoại đứng yên cho độ lệch không 0,0163 m/s² và nhiễu $\sigma = 0{,}0314$ m/s². Độ lệch không được trừ khỏi mọi số đọc.

## Độ giật ở ba bước

Đoạn kiểm thử tính độ giật bằng sai phân trung tâm với các bước $h = 0{,}01$; 0,04 và 0,16 s. Khi điện thoại đứng yên, độ giật thật bằng 0, nên các sai phân này chỉ cho thấy nhiễu. Độ lệch chuẩn của chúng là 2,14; 0,548 và 0,140 m/s³. @eq:drv-noise dự đoán $\sigma/(\sqrt2\,h)$: 2,22; 0,556 và 0,139 m/s³. Mỗi giá trị đo được khớp với dự đoán của nó trong phạm vi 4 phần trăm. Bước gấp bốn thì nhiễu còn một phần tư.

Trong lúc đẩy, bước có tác dụng theo chiều ngược lại. Với $h = 0{,}01$ s, độ giật lớn nhất là 410 m/s³. Với $h = 0{,}04$ s nó là 218 m/s³, còn với $h = 0{,}16$ s thì chỉ 55 m/s³. Cú đẩy trong mô hình có độ giật lớn nhất $\pi P/\tau = 419$ m/s³, với $P = 20$ m/s² và $\tau = 0{,}15$ s. Vậy bước nhỏ nhất cho kết quả gần nhất. Cú đẩy kéo dài 0,15 s, còn một sai phân trung tâm với $h = 0{,}16$ s trải trên 0,32 s, hơn hai lần cú đẩy. Sai số cắt cụt của nó không còn nhỏ; nó làm cú đẩy bị nhòe ra. Ở đây tín hiệu lớn còn nhiễu nhỏ, nên bước nhỏ nhất thắng.

Lúc dừng, gia tốc nhảy từ $-2{,}45$ m/s² về 0 giữa hai số đọc. Một bước nhảy không có đạo hàm. Sai phân qua bước nhảy bằng độ lớn bước nhảy chia cho $2h$, khoảng $2{,}45/(2h)$. Đoạn kiểm thử tìm được 124,9; 31,5 và 7,9 m/s³. Các giá trị này tăng khi bước giảm, gần với $2{,}45/(2h) = 122{,}5$; 30,6 và 7,7 m/s³. Bước nhỏ hơn làm đỉnh cao hơn và hẹp hơn, và nó không bao giờ hội tụ. Điều độ giật cho ta là thời điểm dừng: đỉnh với $h = 0{,}01$ s đánh dấu bước nhảy giữa 1,62 s và 1,63 s.

::: figure fig:drv-lab {fig=f5-04-lab width=1}
Số đọc mô phỏng của một chiếc điện thoại bị đẩy trên mặt bàn, lấy từ bộ dữ liệu phone-push. (a) Gia tốc dọc trục dài, sau mỗi 0,01 s, sau khi đã trừ độ lệch không. Hình đánh dấu cú đẩy, đoạn trượt với gia tốc khoảng $-2{,}45$ m/s², và lúc dừng giữa 1,62 s và 1,63 s. (b) Độ giật tính bằng sai phân trung tâm với các bước $h = 0{,}01$ s (chấm rỗng), 0,04 s (đường cong màu đen) và 0,16 s (đường cong màu nhấn).
:::

## Tốc độ khi bắt đầu trượt

Từ 1,16 s tới lúc dừng, lực duy nhất dọc mặt bàn là ma sát, và gia tốc hãm không đổi. Trung bình của nó trên 47 số đọc của đoạn trượt là $a_\mathrm{f} = 2{,}451$ m/s². Độ lệch chuẩn của trung bình là $\sigma/\sqrt{47} = 0{,}005$ m/s². Lấy thời điểm dừng là $t_\mathrm{s} = 1{,}625$ s, ở giữa hai số đọc hai bên bước nhảy. Đoạn trượt bắt đầu ở số đọc đầu tiên trên đoạn bằng, $t_\mathrm{p} = 1{,}16$ s.

Với gia tốc hãm không đổi, tốc độ giảm theo một đường thẳng về 0 tại $t_\mathrm{s}$. Vậy tốc độ tại $t_\mathrm{p}$ là

$$ v_\mathrm{p} = a_\mathrm{f}(t_\mathrm{s} - t_\mathrm{p}) = 2.451 \times 0.465 = 1.140\ \mathrm{m/s}. $$

Mỗi thời điểm trong hai thời điểm đó nằm đâu đó trong phạm vi nửa khoảng lấy mẫu, $\pm 0{,}005$ s, quanh giá trị của nó. Một phân bố chữ nhật có bề rộng đó có độ bất định chuẩn $0{,}005/\sqrt3 = 0{,}0029$ s. Hai thời điểm là độc lập, nên $u(t_\mathrm{s} - t_\mathrm{p}) = 0{,}0041$ s, bằng 0,88 phần trăm của 0,465 s. Gia tốc hãm góp thêm 0,19 phần trăm. Gộp lại, ta có $v_\mathrm{p} = 1{,}140 \pm 0{,}010$ m/s. Tốc độ trong mô hình là 1,143 m/s tại 1,16 s, nằm trong phạm vi độ bất định.

Trong đoạn trượt, điện thoại đi được quãng đường $v_\mathrm{p}(t_\mathrm{s} - t_\mathrm{p})/2 = 0{,}265$ m. Độ bất định tương đối của quãng đường đó là $\sqrt{(2 \times 0{,}0088)^2 + 0{,}0019^2} = 1{,}8$ phần trăm, nên nó bằng $0{,}265 \pm 0{,}005$ m. Thước cho $0{,}363 \pm 0{,}002$ m tính từ vạch xuất phát. Hiệu số, $0{,}098 \pm 0{,}005$ m, là quãng đường đi được trước 1,16 s. Con số đó có hợp lí không? Điện thoại rời chỗ gần 1,02 s và đạt 1,14 m/s lúc 1,16 s. Trong 0,14 s đó, tốc độ trung bình của nó nằm giữa 0 và 1,14 m/s. Vậy trong lúc đẩy, điện thoại đi được từ 0 đến 0,16 m, và 0,098 m nằm trong khoảng đó. Muốn kiểm tra chặt hơn, cần toàn bộ bản ghi tốc độ trong lúc đẩy, và việc đó cần một tích phân, chủ đề của chương sau.

Bản ghi của chính bạn sẽ khác. Một gia tốc kế thật có lọc các số đọc, nên bước nhảy lúc dừng bị trải ra trên vài số đọc. Độ lệch không có thể trôi, và mặt bàn có thể không nằm ngang. Một độ nghiêng 1° cộng thêm $g \sin 1° = 0{,}17$ m/s² vào mọi số đọc dọc theo mặt nghiêng, nên hãy đo độ lệch không cả trước và sau thí nghiệm.

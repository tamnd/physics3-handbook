---
title: "Thực hành: sự trôi của một đồng hồ"
source: content/F5-computational-physics/02-numbers-in-a-computer/06-flt-patriot-lab.md
source_hash: "b1b12b75"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương đã kể chuyện đồng hồ của Patriot. Bài thực hành này dựng lại đồng hồ đó trong một chương trình và đối chiếu nó với bảng của báo cáo GAO. Sau đó nó thử ba cách khác để giữ cùng một thời gian. Ở đây không có gì được đo, và cũng không có số đọc nào là mô phỏng. Mọi con số dưới đây đều do các chương trình của `examples/F5/floats` in ra, còn bảng dùng để đối chiếu là bảng đã công bố [@gao1992].

::: lab lab:flt-clock-drift (Sự trôi của một đồng hồ) {kind=reproduction}
*Mục tiêu.* Tái tạo sai số 0,3433 s sau 100 giờ trong báo cáo GAO. So nó với ba đồng hồ khác cùng đếm phần mười giây trong cùng thời gian. Giải thích từng sai số bằng các khoảng cách của số dấu phẩy động.

*Dụng cụ.* Một máy tính có Go. Mỗi lần chạy mất vài giây.

*Các bước.*

1. Viết một hàm cắt 1/10 sau $n$ chữ số nhị phân, trả về giá trị được giữ và phần bị bỏ, như `ChoppedTenth`. Kiểm tra rằng với $n = 23$, phần bị bỏ là $0{,}1 \times 2^{-20}$ s.
2. Nhân phần bị bỏ với số phần mười giây trong 1, 8, 20, 48, 72 và 100 giờ. So các sai số với bảng của báo cáo, được in tới 0,0001 s.
3. Viết một vòng lặp đếm $n$ nhịp và trả về thời gian theo bốn cách. Hai đồng hồ nhân số đếm, với phần mười đã cắt và với `float32(0.1)`. Hai đồng hồ cộng 0,1 mỗi nhịp một lần, trong `float32` và trong `float64`.
4. In bốn sai số sau cùng sáu khoảng thời gian, lấy thời gian chính xác $n/10$ s làm mốc.
5. In sai số của tổng `float32` sau mỗi mười lăm phút rồi vẽ nó. Đánh dấu những thời điểm tổng vượt qua $2^{15}$, $2^{16}$, $2^{17}$ và $2^{18}$ s.
6. Với mỗi đồng hồ, dự đoán sai số sau 100 giờ từ sai số của một nhịp, rồi so sánh.
:::

::: example ex:flt-patriot (Độ trôi của Patriot suy từ thanh ghi của nó)
Thanh ghi giữ 1/10 trong hệ nhị phân, cắt sau 23 chữ số sau dấu phẩy. Tìm sai số sau 100 giờ.

*Giá trị được giữ.* $2^{23}/10 = 838860{,}8$, nên thanh ghi giữ $838860/2^{23}$ và bỏ đi $0{,}8/2^{23} = 0{,}1 \times 2^{-20} = 9{,}5367 \times 10^{-8}$:

```go file=examples/F5/floats/floats.go region=chop
// ChoppedTenth returns 1/10 chopped after n binary digits, v, and
// what the chopping drops, e = 1/10 - v, for n up to 60.
func ChoppedTenth(n uint) (v, e float64) {
    p := uint64(1) << n
    m, r := p/10, p%10 // 2^n/10 = m + r/10
    return float64(m) / float64(p), float64(r) / 10 / float64(p)
}
```

Một giá trị bị cắt đúng tới một đơn vị của chữ số cuối của thanh ghi, $2^{-23}$, và luôn nhỏ hơn giá trị thật. Nếu làm tròn tới số gần nhất, thanh ghi đã giữ $838861/2^{23}$, lớn hơn $0{,}2/2^{23}$, tức là sai nhỏ hơn bốn lần.

*Số đếm.* Sau 100 giờ, đồng hồ đã đếm $100 \times 36000 = 3{,}6 \times 10^6$ phần mười giây. Mỗi lần đều đổi bằng cùng một giá trị đã cắt, nên sai số của một phần mười được cộng $3{,}6 \times 10^6$ lần theo một chiều. Thời gian bị thiếu $3{,}6 \times 10^6 \times 9{,}5367 \times 10^{-8} = 0{,}34332$ s. Phép kiểm thử so quy tắc này với toàn bộ bảng của báo cáo:

```go file=examples/F5/floats/floats_test.go region=gao
// TestDrift compares Drift with the inaccuracy of the table of
// Appendix II of the GAO report, printed to 0.0001 s.
func TestDrift(t *testing.T) {
    table := []struct{ hours, gao float64 }{
        {1, 0.0034}, {8, 0.0275}, {20, 0.0687},
        {48, 0.1648}, {72, 0.2472}, {100, 0.3433},
    }
    for _, r := range table {
        if got := Drift(r.hours, 23); math.Abs(got-r.gao) > 0.00005 {
            t.Errorf("Drift(%g, 23) = %.6f s, GAO %.4f s", r.hours, got, r.gao)
        }
    }
}
```

Phép kiểm thử đạt, nên sáu con số của báo cáo chỉ do việc cắt mà ra. Với một phần mười được làm tròn, đồng hồ sẽ chạy nhanh 0,086 s sau 100 giờ.
:::

## Bốn đồng hồ

`Clock` giữ thời gian theo bốn cách của bước 3:

```go file=examples/F5/floats/clock.go region=clock
// Clock returns the time after n ticks of a tenth of a second, found
// in four ways: the count times 1/10 chopped after 23 binary digits,
// as in the Patriot; the count times the float32 nearest 1/10, with
// the product taken in float64; and the sum of 1/10 added once a tick
// in float32 and in float64.
func Clock(n int) (patriot, count32, sum32, sum64 float64) {
    v, _ := ChoppedTenth(23)
    var s32 float32
    var s64 float64
    for i := 0; i < n; i++ {
        s32 += 0.1
        s64 += 0.1
    }
    tenth32 := float64(float32(0.1)) // 0.100000001490116...
    return float64(n) * v, float64(n) * tenth32, float64(s32), s64
}
```

Ví dụ in bốn sai số, tính bằng giây, sau các số giờ của báo cáo:

```go file=examples/F5/floats/clock_test.go region=clockexample
func ExampleClock() {
    for _, h := range []int{1, 8, 20, 48, 72, 100} {
        n := h * 36000 // tenths of a second
        p, c, s32, s64 := Clock(n)
        t := float64(n) / 10 // exact
        fmt.Printf("%3d %8.4f %8.5f %9.2f %10.2e\n", h, p-t, c-t, s32-t, s64-t)
    }
    // Output:
    //   1  -0.0034  0.00005      1.16  -2.18e-09
    //   8  -0.0275  0.00043    -74.88  -1.39e-07
    //  20  -0.0687  0.00107    520.84  -2.97e-07
    //  48  -0.1648  0.00257  -1275.22   5.57e-06
    //  72  -0.2472  0.00386  -6675.22   1.06e-05
    // 100  -0.3433  0.00536 -12975.22  -1.20e-05
}
```

Cột thứ hai chính là bảng của báo cáo, khớp từng chữ số. Cột thứ ba đến từ số `float32` gần 1/10 nhất, $0{,}100000001490116$. Số này được làm tròn và có 24 bit có nghĩa. Sai số của nó là $+1{,}49 \times 10^{-9}$ s mỗi nhịp, nhỏ hơn 64 lần so với thanh ghi bị cắt, và lên tới $+0{,}00536$ s sau 100 giờ. Cả hai đều là tích của số đếm với một số cố định, nên mỗi sai số tăng tỉ lệ với thời gian, như @fig:flt-clock (a) cho thấy.

Tổng `float32` tệ hơn nhiều. Mỗi phép cộng được làm tròn theo khoảng cách tại tổng, và khoảng cách đó lớn dần khi tổng lớn dần. Giữa $2^{15}$ và $2^{16}$ s, khoảng cách là $2^{-8}$ s, và 0,1 bằng $25{,}6$ khoảng cách. Vậy mỗi nhịp cộng thêm 26 khoảng cách, tức 0,1015625 s, thừa 1,5625 phần trăm. Giữa $2^{16}$ và $2^{17}$ s, 0,1 bằng 12,8 khoảng cách $2^{-7}$, và mỗi nhịp lại cộng 0,1015625 s. Trên $2^{17}$ s, 0,1 bằng 6,4 khoảng cách $2^{-6}$, và mỗi nhịp chỉ cộng 6 khoảng cách, tức 0,09375 s, thiếu 6,25 phần trăm. Vì vậy đồng hồ chạy nhanh từ giờ thứ 9,13 đến giờ thứ 36,01, lên tới $+1421$ s, rồi chạy chậm. Sau 100 giờ, nó chậm 12975 s, tức hơn ba giờ rưỡi (@fig:flt-clock (b)). Sai số của mỗi nhịp cố định trong mỗi khoảng giữa hai lũy thừa của 2, nên đồ thị là các đoạn thẳng, không phải một bước ngẫu nhiên.

Tổng `float64` theo cùng quy tắc, với các khoảng cách nhỏ hơn $2^{29}$ lần. Sai số mỗi nhịp của nó cũng cố định trong mỗi khoảng giữa hai lũy thừa của 2, nhưng đổi dấu từ khoảng này sang khoảng kế tiếp. Nó bằng $-1{,}46 \times 10^{-12}$ s giữa $2^{14}$ và $2^{16}$ s, $+5{,}82 \times 10^{-12}$ s cho tới $2^{18}$ s, và $-2{,}33 \times 10^{-11}$ s ở trên đó. Vậy các phần này triệt tiêu nhau một phần. Sau 100 giờ, sai số là $-1{,}20 \times 10^{-5}$ s. Giá trị này nằm giữa ước lượng bước ngẫu nhiên của @eq:flt-walk, $2{,}0 \times 10^{-8}$ s, và cận của @eq:flt-sum-bound, $5{,}4 \times 10^{-5}$ s, và gần cận hơn nhiều.

::: figure fig:flt-clock {fig=f5-02-clock width=1}
Bốn đồng hồ đếm phần mười giây trong 100 giờ, ghi lại sau mỗi mười lăm phút, tính bằng `Clock`. (a) Độ lớn của sai số. Đường có màu: số đếm nhân 1/10 cắt sau 23 chữ số nhị phân, như ở Patriot. Đường đen: số đếm nhân số `float32` gần 1/10 nhất. Các chấm: tổng của 0,1 trong `float64`, mỗi nhịp một phép cộng. (b) Sai số của tổng 0,1 trong `float32`. Các đường chấm đánh dấu những chỗ tổng vượt qua $2^{15}$, $2^{16}$, $2^{17}$ và $2^{18}$ s. Trên $2^{15}$ s, mỗi nhịp cộng thừa 1,5625 phần trăm, và trên $2^{17}$ s thì cộng thiếu 6,25 phần trăm.
:::

## Bài thực hành cho thấy gì

Đồng hồ tốt nhất trong bốn cái đếm các nhịp bằng một số nguyên và chỉ đổi một lần. Nó dùng giá trị tốt nhất của 1/10 mà nó giữ được. Sai số của nó là sai số của một giá trị ấy nhân với số đếm. Sai số tăng theo thời gian. Vì thế một đồng hồ phải chạy nhiều ngày cần một giá trị 1/10 đúng tới nhiều chữ số hơn mức mà những lần chạy một giờ gợi ý. Tổng của cùng một bước, làm tròn ở mỗi nhịp, thì bị khoảng cách tại tổng chi phối. Nó sai về một phía hàng giờ liền, tới 6 phần trăm trong `float32`. Điều này cũng đúng với thời gian của mọi mô phỏng: hãy tính $t = n\,\Delta t$ từ số bước, thay vì cộng $\Delta t$ ở mỗi bước.

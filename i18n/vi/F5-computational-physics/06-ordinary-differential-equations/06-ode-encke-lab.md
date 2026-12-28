---
title: "Thực hành: sao chổi Encke so với JPL"
source: content/F5-computational-physics/06-ordinary-differential-equations/06-ode-encke-lab.md
source_hash: "46124fc7"
translator: agent
reviewed_by: ""
---

@sec:ode-comet đã xây một mô hình sao chổi lệch khỏi Horizons không quá 114 km trong mười năm. Bài thực hành này tháo rời mô hình ấy. Nó hỏi những thành phần nào quan trọng, trong 114 km bao nhiêu là của mô hình và bao nhiêu là của các bước, và độ chính xác ấy tốn kém tới đâu. Dữ liệu là thật: các vị trí của JPL Horizons trong bộ dữ liệu `horizons-encke`.

::: lab lab:ode-encke (Sao chổi Encke so với JPL) {kind=data data=horizons-encke}
*Mục tiêu.* Theo sao chổi 2P/Encke trong mười năm với những mô hình ngày càng chi tiết. Tìm xem vật nào và lực nào quan trọng, và sai số của các bước lớn tới đâu. Tìm cách rẻ nhất để đạt một độ chính xác cho trước.

*Dữ liệu.* Tệp `extract/vectors.csv` của bộ dữ liệu `horizons-encke`. Tệp có 366 hàng cho mỗi vật, cứ 10 ngày một hàng, từ 1 tháng 1 năm 2017 đến 30 tháng 12 năm 2026. Mỗi hàng cho vị trí tính bằng au và vận tốc tính bằng au/ngày của sao chổi, của Mặt Trời hoặc của một hành tinh. Hệ toạ độ có gốc ở khối tâm Hệ Mặt Trời và dùng mặt phẳng hoàng đạo J2000. Các hành tinh lấy từ lịch thiên văn DE441, còn sao chổi lấy từ nghiệm quỹ đạo của JPL [@horizons2026]. Các vị trí được làm tròn tới $10^{-10}$ au, khoảng 15 m.

*Các bước.*

1. Trong thư mục `examples` của cuốn sổ tay, chạy `go run ./F5/encke`. Chương trình theo sao chổi quanh riêng Mặt Trời. Nó in khoảng cách tới Mặt Trời và sai số vào đầu mỗi năm.
2. Thêm các hành tinh bằng `-planets jupiter`, rồi `-planets jupiter,saturn`, rồi `-planets all`. Ghi lại sai số sau mười năm và số bước.
3. Thêm khí phụt bằng `-jets`, rồi thêm tương đối tính bằng `-gr`. Thử cả `-planets all -gr`, không có khí phụt.
4. Lần lượt bỏ từng hành tinh khỏi mô hình đầy đủ. Chẳng hạn, `-planets mercury,venus,earth,mars,saturn,uranus,neptune -jets -gr` bỏ Sao Mộc. Xếp hạng các hành tinh theo sai số mà việc bỏ mỗi hành tinh để lại.
5. Với mô hình đầy đủ, đổi dung sai bằng `-tol 1e-10`, `-tol 1e-13` và `-tol 1e-14`. Rồi đi các bước RK4 cố định với `-h 1`, `-h 0.5`, `-h 0.25`, `-h 0.125` và `-h 0.0625`, tính bằng ngày.
6. Đếm số lần tính độ dốc của mỗi lượt chạy. Một bước thích nghi thử một bước RK4 chia đôi, tốn 12 lần tính độ dốc, dù bước đó được nhận hay bị loại. Một bước cố định tốn 4. Vẽ sai số sau mười năm theo số lần tính độ dốc.
:::

Chương trình đọc các cờ thành một mô hình, rồi chạy nó bằng hàm `Run` ở @sec:ode-comet:

```go file=examples/F5/encke/encke.go region=model
// model builds the model from the flags: the Sun, the planets named in the
// comma list (or all eight), and the two small forces.
func model(list string, jets, gr bool) (rk4.Model, error) {
    m := rk4.Model{Bodies: []string{"sun"}, Jets: jets, Relativity: gr}
    if list == "all" {
        m.Bodies = append(m.Bodies, planets...)
        return m, nil
    }
    for _, p := range strings.Split(list, ",") {
        if p == "" {
            continue
        }
        if _, ok := rk4.GM[p]; !ok || p == "sun" {
            return m, fmt.Errorf("unknown planet %q", p)
        }
        m.Bodies = append(m.Bodies, p)
    }
    return m, nil
}
```

```go file=examples/F5/encke/encke.go region=report
// report prints the distance from the Sun and the error of the position at
// the start of each year, then the work done.
func report(w io.Writer, data map[string][]rk4.Vector, m rk4.Model, h, tol float64) {
    tr := rk4.Run(data, m, h, tol)
    fmt.Fprintln(w, "year  r (au)  error (km)")
    for i := 0; i <= 10; i++ {
        k := min(int(math.Round(float64(i)*365.25/10)), len(tr.JD)-1)
        fmt.Fprintf(w, "%4.1f  %6.3f  %10.0f\n", (tr.JD[k]-tr.JD[0])/365.25, tr.R[k], tr.Err[k])
    }
    fmt.Fprintf(w, "%d steps, %d lost, error after ten years %.0f km\n", tr.Steps, tr.Lost, tr.Err[len(tr.Err)-1])
}
```

## Mô hình, từng phần một

Bước 1, với riêng Mặt Trời, in ra

    year  r (au)  error (km)
     0.0   1.393           0
     1.0   3.381       36201
     2.0   4.067      173368
     3.0   2.521      442309
     4.0   2.653      284225
     5.0   4.079     1386214
     6.0   3.298     8099709
     7.0   1.608    23539838
     8.0   3.904     5594242
     9.0   3.747     7306732
    10.0   0.784    42058577
    2121 steps, 0 lost, error after ten years 42058577 km

Cột $r$ là khoảng cách từ sao chổi tính được tới Mặt Trời. Ở hàng cuối nó là 0,784 au, trong khi sao chổi của Horizons cách Mặt Trời 0,998 au. Sai số tăng gấp năm lần từ năm thứ 5 đến năm thứ 6, qua lần sao chổi đi ngang Sao Mộc vào tháng 1 năm 2022.

Mô hình đầy đủ ở bước 3, `-planets all -jets -gr`, in ra

    year  r (au)  error (km)
     0.0   1.393           0
     1.0   3.381           1
     2.0   4.066           3
     3.0   2.519           8
     4.0   2.654           7
     5.0   4.087           5
     6.0   3.348          16
     7.0   1.479          42
     8.0   3.881          11
     9.0   3.788          24
    10.0   0.998         114
    6461 steps, 1 lost, error after ten years 114 km

Sai số lớn nhất khi sao chổi ở gần Mặt Trời, tại $r = 1{,}479$ au và 0,998 au, và nhỏ nhất gần điểm viễn nhật. Đó chính là độ trễ về thời gian ở @sec:ode-comet, đổi ra km qua tốc độ của sao chổi.

Thứ tự thêm các thành phần cũng có ý nghĩa. Với các hành tinh và tương đối tính nhưng không có khí phụt, sai số sau mười năm là 24 498 km, so với 25 741 km khi không có cả hai. Tương đối tính có vẻ chẳng làm được bao nhiêu. Nhưng thêm vào sau khí phụt, nó giảm sai số từ 1132 km xuống 114 km. Một số hạng nhỏ chỉ lộ ra khi các sai số lớn hơn đã được loại bỏ.

## Những hành tinh nào quan trọng

Hàm kiểm thử `ExampleRun_lab` chạy lần lượt các mô hình của @tbl:ode-models, rồi chạy mô hình đầy đủ, mỗi lần bỏ đi một hành tinh:

```go file=examples/F5/rk4/encke_test.go region=lab
func ExampleRun_lab() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
    all := append([]string{"sun"}, planets...)
    cases := []struct {
        name string
        m    Model
    }{
        {"Sun, Jupiter, Saturn", Model{Bodies: []string{"sun", "jupiter", "saturn"}}},
        {"eight planets", Model{Bodies: all}},
        {"and jets", Model{Bodies: all, Jets: true}},
        {"and relativity", Model{Bodies: all, Jets: true, Relativity: true}},
    }
    for i, p := range planets {
        b := append([]string{"sun"}, planets[:i]...)
        b = append(b, planets[i+1:]...)
        cases = append(cases, struct {
            name string
            m    Model
        }{"full, without " + p, Model{Bodies: b, Jets: true, Relativity: true}})
    }
    fmt.Println("model                    steps  error (km) after 10 y")
    for _, c := range cases {
        tr := Run(data, c.m, 0, 1e-12)
        fmt.Printf("%-23s  %5d  %9.0f\n", c.name, tr.Steps, tr.Err[365])
    }
    // Output:
    // model                    steps  error (km) after 10 y
    // Sun, Jupiter, Saturn      1425    1448697
    // eight planets             6461      25741
    // and jets                  6461       1132
    // and relativity            6461        114
    // full, without mercury     3083      12557
    // full, without venus       6461     663706
    // full, without earth       6463     732563
    // full, without mars        6463      89524
    // full, without jupiter     6473   43307531
    // full, without saturn      6516      20251
    // full, without uranus      6700       2954
    // full, without neptune     7136       4336
}
```

Sao Mộc quan trọng nhất: không có nó, sao chổi lệch 43 triệu km, xa như khi chỉ có riêng Mặt Trời. Tiếp theo là Trái Đất với 733 000 km và Sao Kim với 664 000 km. Sao Hoả, Sao Thổ và Sao Thuỷ theo sau, với 90 000, 20 000 và 12 600 km. Hai hành tinh khổng lồ ở xa để lại 2954 và 4336 km. Ngay cả Sao Thiên Vương, với phần đóng góp $1{,}8 \times 10^{-10}\ \mathrm{m/s^2}$ trong @tbl:ode-pulls, cũng để lại sai số gấp 26 lần sai số của mô hình đầy đủ.

Thứ tự này không theo độ lớn trong @tbl:ode-pulls. Sao Hoả có phần đóng góp nhỏ nhất trong các hành tinh trong, vậy mà lại quan trọng hơn Sao Thuỷ hay Sao Thổ. Lực hút tác dụng ở đâu và khi nào cũng quan trọng như độ lớn của nó. Một lực hút làm thay đổi chu kì của sao chổi sẽ dịch chuyển mọi lần trở lại về sau, và độ dịch ấy tích tụ dần.

Số bước cũng thay đổi. Không có Sao Thuỷ, bộ giải chỉ cần 3083 bước thay vì 6461. Không có Sao Thiên Vương, nó cần 6700 bước, và không có Sao Hải Vương thì 7136. Phần cuối của bài thực hành giải thích cả hai điều này.

## Bước hay mô hình?

Lượt chạy với mô hình đầy đủ có hai loại sai số. Mô hình bỏ sót một số thứ, như các tiểu hành tinh mà Horizons có tính đến. Các bước thêm sai số của riêng chúng, do dung sai quyết định. Bước 5 tách hai loại ấy ra. @tbl:ode-cost cho kết quả của `ExampleRun_cost`, hàm lặp lại các lượt chạy của bước 5 và chạy thêm với dung sai $10^{-9}$:

```go file=examples/F5/rk4/encke_test.go region=cost
func ExampleRun_cost() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    planets := []string{"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
    full := Model{Bodies: append([]string{"sun"}, planets...), Jets: true, Relativity: true}
    fmt.Println("step              steps  lost  slopes  error (km) after 10 y")
    for _, tol := range []float64{1e-9, 1e-10, 1e-11, 1e-12, 1e-13, 1e-14} {
        tr := Run(data, full, 0, tol)
        fmt.Printf("tolerance %5.0e  %6d  %4d  %6d  %9.0f\n", tol, tr.Steps, tr.Lost, 12*(tr.Steps+tr.Lost), tr.Err[365])
    }
    for _, h := range []float64{1, 0.5, 0.25, 0.125, 0.0625} {
        tr := Run(data, full, h, 0)
        fmt.Printf("fixed %6.4f d   %6d  %4d  %6d  %9.0f\n", h, tr.Steps, 0, 4*tr.Steps, tr.Err[365])
    }
    // Output:
    // step              steps  lost  slopes  error (km) after 10 y
    // tolerance 1e-09    1803    28   21972      89343
    // tolerance 1e-10    2717     5   32664      10690
    // tolerance 1e-11    4158     2   49920       1125
    // tolerance 1e-12    6461     1   77544        114
    // tolerance 1e-13   10163     1  121968         13
    // tolerance 1e-14   15985     2  191844          3
    // fixed 1.0000 d     3650     0   14600     143763
    // fixed 0.5000 d     7300     0   29200       4589
    // fixed 0.2500 d    14600     0   58400        148
    // fixed 0.1250 d    29200     0  116800          4
    // fixed 0.0625 d    58400     0  233600          2
}
```

| Bước | Số bước | Bị loại | Số lần tính độ dốc | Sai số sau 10 năm (km) |
| --- | --- | --- | --- | --- |
| $\mathrm{Tol} = 10^{-9}$ | 1803 | 28 | 21 972 | 89 343 |
| $\mathrm{Tol} = 10^{-10}$ | 2717 | 5 | 32 664 | 10 690 |
| $\mathrm{Tol} = 10^{-11}$ | 4158 | 2 | 49 920 | 1125 |
| $\mathrm{Tol} = 10^{-12}$ | 6461 | 1 | 77 544 | 114 |
| $\mathrm{Tol} = 10^{-13}$ | 10 163 | 1 | 121 968 | 13 |
| $\mathrm{Tol} = 10^{-14}$ | 15 985 | 2 | 191 844 | 3 |
| $h = 1$ ngày | 3650 | 0 | 14 600 | 143 763 |
| $h = 0{,}5$ ngày | 7300 | 0 | 29 200 | 4589 |
| $h = 0{,}25$ ngày | 14 600 | 0 | 58 400 | 148 |
| $h = 0{,}125$ ngày | 29 200 | 0 | 116 800 | 4 |
| $h = 0{,}0625$ ngày | 58 400 | 0 | 233 600 | 2 |

: Mô hình đầy đủ của sao chổi với bước thích nghi và với các bước RK4 cố định, so với horizons-encke. Một bước thích nghi tốn 12 lần tính độ dốc, dù được nhận hay bị loại, còn một bước cố định tốn 4. {#tbl:ode-cost}

Cho tới $10^{-13}$, mỗi lần dung sai giảm mười lần thì sai số giảm từ 8 đến 10 lần. Mỗi lần chia đôi bước cố định, từ 1 ngày xuống 0,25 ngày, sai số giảm khoảng 31 lần. Cả hai dãy đều dừng ở 2 đến 3 km, nơi chúng gần như thôi giảm. Cái sàn ấy là chênh lệch giữa mô hình này và mô hình của Horizons. Phía trên sàn, sai số chủ yếu là sai số của các bước.

Vậy 114 km của mô hình đầy đủ gần như toàn bộ là sai số của các bước, ở dung sai $10^{-12}$. Bản thân mô hình khớp với Horizons tới vài km. Lượt chạy với $h = 1/16$ ngày không bao giờ lệch quá 6 km, và kết thúc ở mức lệch 2 km. Phần chênh lệch còn lại có thể có nhiều nguồn. Horizons thêm mười sáu tiểu hành tinh lớn nhất, và tính cả hiệu ứng tương đối tính cho các hành tinh. Phương pháp tích phân và các hằng số của nó cũng khác với ở đây. Bài thực hành không tách riêng các nguồn này.

Một bước RK4 cố định có bậc 4, và sai số toàn cục của nó không vượt quá $Ch^4$ (@sec:ode-runge-kutta). Ở đây mỗi lần chia đôi bước, sai số giảm khoảng 31 lần, gần với $2^5 = 32$ hơn là 16. Một cận bậc 4 không cấm sai số giảm nhanh hơn trên một khoảng nào đó của bước. Nó chỉ bảo đảm rằng sai số giảm ít nhất nhanh như thế khi bước đã đủ ngắn.

## Chi phí {#sec:ode-encke-cost}

@fig:ode-lab (a) vẽ sai số theo số lần tính độ dốc. Với mô hình đầy đủ, bước cố định là cách rẻ hơn. Với 116 800 lần tính độ dốc, nó kết thúc ở mức lệch 4 km. Bước thích nghi với $10^{-13}$ tốn 121 968 lần tính độ dốc để được 13 km.

::: figure fig:ode-lab {fig=f5-06-lab width=1}
Chi phí của mô hình đầy đủ cho sao chổi 2P/Encke, từ các lượt chạy trong @tbl:ode-cost. (a) Sai số sau mười năm theo số lần tính độ dốc, cả hai theo thang logarit. Các đường ứng với bước thích nghi với dung sai từ $10^{-9}$ đến $10^{-14}$ (màu nhấn), và các bước RK4 cố định từ 1 ngày đến 1/16 ngày (màu đen). (b) Bước mà bộ giải giữ cho bước kế tiếp, tính bằng ngày theo thang logarit, với dung sai $10^{-12}$. Các đường ứng với riêng Mặt Trời (màu đen) và mô hình đầy đủ (màu nhấn).
:::

Kết quả này đảo ngược kết quả ở @sec:ode-adaptive, nơi bước thích nghi rẻ hơn 16 lần (@exr:ode-tol-steps). Lí do nằm ở cách bộ giải đo sai số. Nó so sai số của cả trạng thái với độ dài của cả trạng thái. Sao chổi chỉ chiếm 6 trong 60 con số.

@fig:ode-lab (b) cho thấy hệ quả. Với riêng Mặt Trời, bước đi theo sao chổi. Nó giảm xuống 0,15 ngày tại điểm cận nhật. Ở xa Mặt Trời nó tăng lên khoảng 10 ngày, nơi các hàng dữ liệu cắt ngắn nó. Trong mô hình đầy đủ, bước nằm giữa 0,38 và 0,80 ngày suốt cả thập kỉ. Nó dao động lên xuống 43 lần, khoảng 86 ngày một lần. Sao Thuỷ quay quanh Mặt Trời trong 88 ngày, và sai số của nó quyết định bước ở mọi nơi. Điểm cận nhật của sao chổi hầu như không hiện ra. Không có Sao Thuỷ, bộ giải chỉ cần một nửa số bước. Một bước hầu như không đổi thì chẳng được lợi gì từ việc thích nghi. Mỗi bước thích nghi tốn 12 lần tính độ dốc so với 4, nên bước cố định thắng.

Độ dài của trạng thái cũng góp phần. Sao Thiên Vương và Sao Hải Vương cách khối tâm 20 và 30 au, và chiếm phần lớn độ dài của trạng thái. Lúc đầu độ dài ấy là 37,83 au, khi tính các vận tốc bằng au/ngày. Không có Sao Hải Vương, nó là 23,11 au. Khi đó cùng một sai số là một phần lớn hơn của trạng thái, nên bộ giải rút ngắn bước. Số bước tỉ lệ với căn bậc năm của dung sai. Vì vậy số bước phải tăng thêm $(37{,}83/23{,}11)^{1/5} = 1{,}1036$ lần, thành 7130. Lượt chạy đi 7136 bước. Với riêng Mặt Trời, trạng thái dài 1,40 au, và Sao Mộc làm nó dài 5,63 au. Đó là lí do lượt chạy có Sao Mộc đi ít bước hơn, 1618 so với 2121. Căn bậc năm dự đoán 1605.

Một cách đo sai số tốt hơn sẽ cân mỗi vật theo thang của chính nó, hoặc chỉ theo dõi riêng sao chổi. Vì lí do đó, các thư viện cho phép đặt dung sai riêng cho từng thành phần của trạng thái. Bước thích nghi có lợi khi thang thời gian của cả hệ thay đổi trong lượt chạy. Nó thua khi một vật nhanh quyết định bước cho tất cả các vật khác.

## Sự khớp nhau có nghĩa là gì

Với các bước đủ ngắn, mô hình tái hiện Horizons tới vài km. Horizons chỉ biết sao chổi tới mức 96 đến 476 km. Cả hai con số đều đúng, và chúng trả lời những câu hỏi khác nhau. Con số thứ nhất kiểm tra chương trình và mô hình so với mô hình của JPL. Con số thứ hai cho biết các quan sát xác định quỹ đạo của sao chổi thật chặt tới mức nào.

Các lượt chạy của bạn sẽ cho đúng các con số trong mục này, vì chương trình và dữ liệu là như nhau. Trên một bộ xử lí khác, chữ số cuối có thể khác, vì Go có thể gộp một phép nhân và một phép cộng vào một lần làm tròn. Một lượt chạy trên dữ liệu khác, như một nghiệm quỹ đạo mới hơn hay một sao chổi khác, sẽ cho kết quả khác. Hãy tải dữ liệu từ Horizons với cùng các tuỳ chọn, và so sàn của sai số với độ bất định mà Horizons đưa ra.

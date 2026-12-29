---
title: Phương pháp bootstrap
source: content/F6-data-analysis-for-physicists/06-monte-carlo-errors/03-mce-bootstrap.md
source_hash: "35dd5c3b"
translator: agent:m1ch08
reviewed_by: ""
---

Sai số của một trung bình có công thức $s/\sqrt{N}$, và các mục trên mở rộng nó cho các chuỗi có tương quan. Nhiều thống kê không có công thức như thế, hoặc chỉ có công thức cho mẫu lớn. Trung vị của 15 số đo là một ví dụ, và tỉ số của hai trung bình là một ví dụ khác. Với **phương pháp bootstrap**, Efron tìm sai số của chúng bằng máy tính thay vì bằng công thức [@efron1979]. Phương pháp này coi mẫu là hình ảnh tốt nhất của mật độ đã sinh ra nó, và rút các mẫu mới từ chính mẫu ấy.

## Lấy mẫu lại dữ liệu

Lấy $N$ số đo độc lập $x_1, \dots, x_N$ và một thống kê $\theta(x_1, \dots, x_N)$, chẳng hạn trung vị của chúng. Nếu biết mật độ của các số đo, ta có thể rút từ nó nhiều mẫu cỡ $N$, tính $\theta$ cho mỗi mẫu, rồi lấy độ tản mát. Độ tản mát ấy là sai số của $\theta$. Ta không biết mật độ ấy. Bootstrap dùng mẫu thay cho nó, và đặt trọng số $1/N$ lên mỗi số đo.

Một mẫu cỡ $N$ rút từ mẫu có trọng số này là một danh sách $N$ số đo được chọn ngẫu nhiên, có hoàn lại, trong $N$ số đo. Có số đo xuất hiện hai lần hoặc hơn, có số đo không xuất hiện lần nào. Hãy tính $\theta^*$ cho mỗi mẫu trong $B$ mẫu như thế. Độ lệch chuẩn của $B$ giá trị $\theta^*$ là sai số bootstrap của $\theta$:

```go file=examples/F6/mcerr/mcerr.go region=bootstrap
// Bootstrap returns nb bootstrap values of the statistic stat of the data x. Each value comes from a sample of
// len(x) points drawn from x with replacement, so a point can appear twice or not at all.
func Bootstrap(x []float64, stat func([]float64) float64, nb int, rng *rand.Rand) []float64 {
    vals := make([]float64, nb)
    y := make([]float64, len(x))
    for b := range vals {
        for i := range y {
            y[i] = x[rng.IntN(len(x))]
        }
        vals[b] = stat(y)
    }
    return vals
}
```

Dữ liệu của ta là 15 chu kì của một con lắc dài 1,00 m, bấm giờ từng dao động một bằng đồng hồ bấm giây. Đó là các số đo mô phỏng, rút một lần từ một mật độ chuẩn có trung bình 2,006 s và độ rộng 0,04 s, rồi làm tròn tới 0,01 s:

```go file=examples/F6/mcerr/mcerr.go region=periods
// Long and Short are 15 periods each, in seconds, of a pendulum 1.00 m long and one 0.25 m long, timed one swing
// at a time with a stopwatch. They are simulated readings: drawn once from normal densities with the means 2.006 s
// and 1.003 s of the two lengths and the width 0.04 s of a hand on a stopwatch, and rounded to 0.01 s.
var (
    Long  = []float64{2.00, 2.09, 1.92, 2.10, 2.03, 1.95, 2.06, 1.98, 2.08, 1.99, 2.03, 2.07, 2.06, 2.00, 2.00}
    Short = []float64{1.02, 1.01, 0.92, 0.94, 1.00, 0.98, 1.02, 0.98, 0.98, 1.05, 1.07, 1.01, 0.99, 1.03, 0.95}
)
```

@fig:mce-resample cho thấy ba mẫu bootstrap của 15 chu kì. Mẫu thứ nhất chứa 10 trong 15 số đo, mẫu thứ hai chứa 11, và mẫu thứ ba chứa 8. Trong mẫu thứ ba, chu kì ngắn nhất 1,92 s xuất hiện sáu lần, và trung bình của mẫu ấy tụt xuống 1,985 s. Ba mẫu này là các mẫu đầu tiên của mô phỏng, không được chọn lọc. Mẫu thứ ba là một mẫu hiếm: một mẫu có một số đo xuất hiện từ sáu lần trở lên chỉ đến khoảng một lần trong 260 mẫu. Một mẫu cỡ $N$ bỏ sót mỗi số đo với xác suất $(1 - 1/N)^N$, bằng 0,355 khi $N = 15$ và gần $1/\mathrm{e}$ khi $N$ lớn. Vì thế một mẫu bootstrap chứa khoảng 64 phần trăm số đo, trung bình là 9,7 trong 15.

::: figure fig:mce-resample {fig=f6-06-resample width=1}
Mười lăm chu kì của con lắc dài (hàng trên cùng) và ba mẫu bootstrap đầu tiên của mô phỏng, rút từ chúng có hoàn lại. Mỗi chấm là một số đo, và một chồng chấm là một số đo được rút nhiều hơn một lần. Các mẫu chứa 10, 11 và 8 số đo phân biệt. Vạch dưới mỗi hàng là trung bình của hàng ấy: 2,024 s cho dữ liệu, và 2,007 s, 2,028 s và 1,985 s cho ba mẫu.
:::

Phép thử đầu tiên của phương pháp là trung bình, vì ta biết sai số của nó. Mười lăm chu kì có trung bình 2,024 s và độ lệch chuẩn 0,0529 s, nên $s/\sqrt{N} = 0.0137$ s. Bootstrap với $B = 10\,000$ cho 0,0134 s, lệch khỏi công thức chưa tới 3 phần trăm. Bootstrap dùng trọng số $1/N$, còn công thức của $s$ dùng $1/(N - 1)$. Bài tập @exr:mce-boot-factor chứng tỏ rằng nó phải cho $\sqrt{14/15}$ lần công thức, tức 0,0132 s. Phần chênh 0,0002 s còn lại bằng hai lần sai số ngẫu nhiên của 10 000 mẫu.

## Trung vị của 15 số đo

Trung vị của 15 chu kì là 2,03 s. Với $N$ lớn và các số đo phân bố chuẩn, sai số của một trung vị là $\sqrt{\pi/2}\,\sigma/\sqrt{N}$, lớn hơn sai số của trung bình 25 phần trăm. Với $\sigma = 0.0529$ s, công thức ấy cho 0,0171 s. Lời gọi `Bootstrap(Long, Median, 10000, rng)` cho 0,0238 s, lớn hơn 40 phần trăm.

@fig:mce-boot-median cho thấy vì sao hai con số khác nhau. Trung vị của 15 số đo luôn là một trong các số đo, nên 10 000 trung vị bootstrap chỉ nhận các giá trị của dữ liệu. Ba giá trị chiếm 95 phần trăm số trung vị: 2,00 s với 3769 lần, 2,03 s với 3836 lần, và 2,06 s với 1876 lần. Dữ liệu có ba số đo bằng 2,00 s, hai số đo bằng 2,03 s và hai số đo bằng 2,06 s, cách nhau những khoảng trống 0,03 s. Sai số bootstrap đo cách trung vị nhảy qua các khoảng trống ấy. Công thức giả định một mật độ trơn, còn 15 số đo đã làm tròn thì khác xa một mật độ như thế.

Không con số nào là chính xác. Công thức chỉ đúng khi $N$ lớn. Sai số bootstrap của một trung vị hội tụ chậm khi $N$ tăng, vì nó dựa vào vài số đo gần giữa. Với trung vị của 15 số đo, hãy báo sai số với một chữ số, tức 0,02 s.

::: figure fig:mce-boot-median {fig=f6-06-boot-median width=1}
Trung vị của 10 000 mẫu bootstrap của 15 chu kì, đếm trong các ô rộng 0,005 s. Các trung vị chỉ rơi vào giá trị của các số đo, và ba giá trị trong số đó, 2,00 s, 2,03 s và 2,06 s, chiếm 95 phần trăm. Đường đứt nét đánh dấu trung vị của dữ liệu, 2,03 s. Dải xám là khoảng 95 phần trăm từ 1,99 s đến 2,07 s.
:::

Các giá trị bootstrap cho cả một khoảng lẫn một sai số. Khoảng phân vị chạy từ điểm 2,5 phần trăm tới điểm 97,5 phần trăm của $B$ giá trị $\theta^*$. Với trung vị, nó chạy từ 1,99 s đến 2,07 s, và hai đầu của nó cũng là các số đo. Với một thống kê mà các giá trị bootstrap tạo thành một mật độ chuẩn, khoảng phân vị và $\theta \pm 1.96$ sai số trùng nhau. Ở chỗ chúng khác nhau, khoảng phân vị đi theo hình dạng mà dữ liệu cho nó.

## Tỉ số của hai chu kì

Một con lắc thứ hai, dài 0,25 m, được bấm giờ theo cùng cách. Mười lăm chu kì của nó, `Short` trong đoạn mã ở trên, có trung bình 0,9967 s và độ lệch chuẩn 0,0405 s.

Chu kì của một con lắc tăng theo căn bậc hai của chiều dài. Tỉ số của hai chu kì phải bằng $\sqrt{1.00/0.25} = 2$. Tỉ số của hai trung bình là $2.0240/0.9967 = 2.0308$. Theo phép lan truyền ở @sec:prp-products, sai số của nó có được bằng cách cộng bình phương các sai số tương đối của hai trung bình:

```go file=examples/F6/mcerr/mcerr.go region=propratio
// PropRatio returns the error of Ratio(x, y) by the propagation of F2: the relative errors of the two means,
// SD/sqrt(n) over the mean, added in quadrature.
func PropRatio(x, y []float64) float64 {
    ex := SD(x) / math.Sqrt(float64(len(x))) / Mean(x)
    ey := SD(y) / math.Sqrt(float64(len(y))) / Mean(y)
    return Ratio(x, y) * math.Hypot(ex, ey)
}
```

Kết quả là 0,0253. Bootstrap không cần đạo hàm. Nó lấy mẫu lại mỗi con lắc từ chính 15 chu kì của con lắc ấy, vì hai bộ số đo được đo riêng rẽ, rồi tính tỉ số của hai trung bình mới:

```go file=examples/F6/mcerr/mcerr.go region=bootpairs
// BootPairs is Bootstrap for a statistic of two samples x and y that are measured apart: each bootstrap value
// resamples x and y, each from itself, and computes stat of the two.
func BootPairs(x, y []float64, stat func(x, y []float64) float64, nb int, rng *rand.Rand) []float64 {
    vals := make([]float64, nb)
    bx, by := make([]float64, len(x)), make([]float64, len(y))
    for b := range vals {
        for i := range bx {
            bx[i] = x[rng.IntN(len(x))]
        }
        for i := range by {
            by[i] = y[rng.IntN(len(y))]
        }
        vals[b] = stat(bx, by)
    }
    return vals
}
```

Với $B = 10\,000$, sai số bootstrap là 0,0247, thấp hơn 2 phần trăm so với giá trị lan truyền 0,0253. @fig:mce-boot-ratio cho thấy 10 000 tỉ số. Chúng khớp sát với một mật độ chuẩn, và khoảng phân vị chạy từ 1,984 đến 2,080. Khoảng ấy gần với $2.0308 \pm 1.96 \times 0.0247$, tức từ 1,982 đến 2,079. Tỉ số 2 nằm bên trong, thấp hơn giá trị đo 2,031 là 1,2 sai số. Với tỉ số của hai trung bình có sai số gần 1 phần trăm, phép lan truyền và bootstrap cho cùng kết quả. Bootstrap phát huy giá trị ở chỗ không có công thức nào, hoặc ở chỗ sai số đủ lớn để phép lan truyền bậc nhất không còn đúng.

::: figure fig:mce-boot-ratio {fig=f6-06-boot-ratio width=1}
Tỉ số các chu kì trung bình của hai con lắc cho 10 000 mẫu bootstrap, đếm trong các ô rộng 0,004. Đường cong là một mật độ chuẩn có trung bình 2,0308 và sai số lan truyền 0,0253. Dải xám là khoảng phân vị từ 1,984 đến 2,080. Đường đứt nét là tỉ số 2 của một con lắc dài gấp bốn lần.
:::

## Chọn số mẫu

Sai số bootstrap đến từ $B$ mẫu ngẫu nhiên, nên chính nó cũng có sai số ngẫu nhiên. Với một độ lệch chuẩn tính từ $B$ giá trị, sai số ấy vào khoảng $1/\sqrt{2B}$ lần kết quả, giống như với độ tản mát của các trung bình khối. Mười nghìn mẫu xác định sai số bootstrap tới 0,7 phần trăm, và một nghìn mẫu tới 2 phần trăm. Một khoảng phân vị cần nhiều mẫu hơn, vì chỉ 2,5 phần trăm số mẫu rơi ra ngoài mỗi đầu. Với $B = 10\,000$, mỗi đầu dựa trên 250 giá trị.

Thêm mẫu không bù được cho một mẫu dữ liệu nhỏ. Sai số bootstrap của trung bình của 15 chu kì tự nó đã bất định khoảng $1/\sqrt{2 \times 14} = 19$ phần trăm, vì $s$ cũng bất định như thế. Độ bất định ấy thuộc về dữ liệu, và không giá trị nào của $B$ xóa được nó. Efron và Tibshirani nhận thấy 200 mẫu hiếm khi là quá ít cho một sai số, và họ khuyên dùng khoảng 1000 mẫu cho một khoảng [@efron1993].

Bootstrap giả định các số đo độc lập. Lấy mẫu lại từng điểm của một chuỗi Markov phá vỡ tương quan từ bước này sang bước sau. Khi đó bootstrap trả về sai số ngây thơ $\sigma/\sqrt{N}$ của trường hợp không tương quan. Cách sửa nối mục này với mục trước. Hãy lấy mẫu lại nguyên các khối của chuỗi, với các khối dài hơn nhiều so với $\tau_\mathrm{int}$, để mỗi khối mang theo tương quan của riêng nó. Bootstrap theo khối này làm cho một thống kê bất kì của chuỗi điều mà phương pháp khối làm cho trung bình của nó. @sec:mce-failures thử nó trên chuỗi AR(1).

::: check chk:mce-bootstrap
1. Rút một mẫu bootstrap gồm 15 số đo. Xác suất để một số đo cho trước bị bỏ sót là bao nhiêu?
2. Vì sao một trung vị bootstrap của 15 số đo chỉ có thể nhận các giá trị của các số đo?
3. Một chuỗi Markov với $\tau_\mathrm{int} = 50$ được lấy mẫu lại từng điểm một. Sai số thật của trung bình của nó gấp bao nhiêu lần sai số bootstrap ấy?
:::

---
title: Một sao chổi trong mười năm
source: content/F5-computational-physics/06-ordinary-differential-equations/05-ode-comet.md
source_hash: "0080dbd8"
translator: agent
reviewed_by: ""
---

@sec:ode-adaptive đã theo sao chổi Encke quanh riêng Mặt Trời, như Chương 3. Sao chổi thật còn chịu lực hút của các hành tinh, lực đẩy của chính khí của nó, và một hiệu chỉnh nhỏ của thuyết tương đối. Mục này thêm từng yếu tố một. Mỗi mô hình xuất phát từ trạng thái của sao chổi ngày 1 tháng 1 năm 2017, và được so với các vị trí của JPL Horizons trong mười năm.

## Các phương trình chuyển động

Bộ dữ liệu `horizons-encke` cho vị trí và vận tốc tính từ khối tâm của Hệ Mặt Trời, tức khối tâm của Mặt Trời và các hành tinh. Trong hệ toạ độ này mọi vật đều chuyển động, kể cả Mặt Trời. Vật $i$ ở vị trí $\mathbf{r}_i$ bị mọi vật $j$ khác hút:

$$ \mathbf{r}_i'' = \sum_{j \ne i} \frac{GM_j\,(\mathbf{r}_j - \mathbf{r}_i)}{|\mathbf{r}_j - \mathbf{r}_i|^3}. $$ {#eq:ode-nbody}

Các vật là Mặt Trời và tám hành tinh. Mỗi hành tinh đại diện cho khối tâm của hành tinh ấy cùng các vệ tinh của nó, với tổng $GM$ của chúng. Các giá trị $GM$ lấy từ lịch thiên văn DE440 [@park2021], theo đơn vị $\mathrm{km^3/s^2}$, và chương trình đổi chúng sang $\mathrm{au^3/day^2}$. Sao chổi tuân theo cùng tổng ấy. Khối lượng của nó quá nhỏ để hút ngược lại bất cứ vật nào.

Trạng thái chứa vị trí và vận tốc của từng vật, rồi tới vị trí và vận tốc của sao chổi. Với Mặt Trời và tám hành tinh, đó là 60 con số, như ở @sec:ode-first-order. Hàm `Gravity` trả về vế phải của hệ cho một danh sách vật bất kì:

```go file=examples/F5/rk4/encke.go region=gravity
// Gravity returns the right side of the equations of motion of the bodies
// with the parameters gm (in au³/day²) and of a comet. The state holds the
// position and the velocity of each body and then of the comet, 6 numbers for
// each. Every body pulls every other one and the comet. The comet has no mass,
// so it pulls nothing.
func Gravity(gm []float64) Func {
    nb := len(gm)
    return func(t float64, y, dy []float64) {
        for i := 0; i <= nb; i++ {
            copy(dy[6*i:6*i+3], y[6*i+3:6*i+6])
            dy[6*i+3], dy[6*i+4], dy[6*i+5] = 0, 0, 0
            for j := 0; j < nb; j++ {
                if j == i {
                    continue
                }
                dx := y[6*j] - y[6*i]
                dyy := y[6*j+1] - y[6*i+1]
                dz := y[6*j+2] - y[6*i+2]
                r2 := dx*dx + dyy*dyy + dz*dz
                s := gm[j] / (r2 * math.Sqrt(r2))
                dy[6*i+3] += s * dx
                dy[6*i+4] += s * dyy
                dy[6*i+5] += s * dz
            }
        }
    }
}
```

Chương trình xuất phát từ hàng đầu tiên của dữ liệu. Nó đẩy trạng thái tiến lên bằng bộ giải ở @sec:ode-adaptive, và dừng lại ở mỗi hàng để so sánh. Sai số tại một hàng là khoảng cách giữa hai vị trí tính từ Mặt Trời. Vị trí thứ nhất là sao chổi tính được trừ Mặt Trời tính được. Vị trí thứ hai là sao chổi của Horizons trừ Mặt Trời của Horizons.

## Mặt Trời, Sao Mộc và Sao Thổ

Phép thử đầu tiên lấy riêng Mặt Trời, rồi thêm Sao Mộc, rồi thêm Sao Thổ, với dung sai $10^{-12}$:

```go file=examples/F5/rk4/encke_test.go region=comet
func ExampleRun() {
    data, err := ReadVectors(vectors)
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Println("bodies                  steps  error (km) after 1 y      5 y       10 y")
    for _, b := range [][]string{{"sun"}, {"sun", "jupiter"}, {"sun", "jupiter", "saturn"}} {
        tr := Run(data, Model{Bodies: b}, 0, 1e-12)
        fmt.Printf("%-22s  %5d  %18.0f  %9.0f  %9.0f\n", strings.Join(b, " + "), tr.Steps, tr.Err[36], tr.Err[182], tr.Err[365])
    }
    // Output:
    // bodies                  steps  error (km) after 1 y      5 y       10 y
    // sun                      2121               33967    1298316   42058577
    // sun + jupiter            1618                8418      85538    1446915
    // sun + jupiter + saturn   1425                8104      94404    1448697
}
```

Với riêng Mặt Trời, sao chổi lệch 34 000 km sau một năm và 42 triệu km sau mười năm. Tính theo từng năm, sai số tăng từ 1,4 triệu km sau năm năm lên 8,1 triệu km sau sáu năm (@sec:ode-encke-lab). Giữa hai thời điểm ấy, vào tháng 1 năm 2022, sao chổi đi qua cách Sao Mộc 0,91 au. Đó là lần nó tới gần Sao Mộc nhất trong thập kỉ. Một mô hình không có Sao Mộc bỏ sót lực hút mà sao chổi chịu ở đó.

Sao Mộc giảm sai số sau mười năm xuống 1,45 triệu km, nhỏ hơn 29 lần. Sao Thổ hầu như không thay đổi kết quả cuối. Nó làm sai số nhỏ đi ở một số hàng và lớn lên ở những hàng khác. Clairaut cần cả hai hành tinh khổng lồ cho sao chổi Halley, vì quỹ đạo của nó vươn ra ngoài Sao Hải Vương. Sao chổi Encke không bao giờ ra xa Mặt Trời quá 4,1 au. Quỹ đạo của nó nằm bên trong quỹ đạo Sao Mộc, và cắt quỹ đạo của bốn hành tinh trong.

Các lượt chạy có nhiều vật hơn lại đi ít bước hơn, 1618 và 1425 so với 2121. Đó là một đặc điểm của cách bộ giải đo sai số, và @sec:ode-encke-lab sẽ giải thích.

## Các lực hút lên sao chổi

Điều quan trọng cho sai số là sao chổi chuyển động thế nào so với Mặt Trời. Một hành tinh kéo cả hai, nên phần đóng góp của nó là hiệu giữa lực hút của nó lên sao chổi và lực hút của nó lên Mặt Trời:

$$ \mathbf{a}_j = GM_j\left(\frac{\mathbf{r}_j - \mathbf{r}}{|\mathbf{r}_j - \mathbf{r}|^3} - \frac{\mathbf{r}_j - \mathbf{r}_\odot}{|\mathbf{r}_j - \mathbf{r}_\odot|^3}\right). $$ {#eq:ode-planet-pull}

Ở đây $\mathbf{r}$ là vị trí của sao chổi và $\mathbf{r}_\odot$ là vị trí của Mặt Trời. Ở xa hành tinh, hai số hạng gần như triệt tiêu nhau. Khi sao chổi ở xa một hành tinh, số hạng thứ hai, tức lực hút của hành tinh lên Mặt Trời, có thể là số hạng lớn hơn.

@tbl:ode-pulls cho độ lớn của các gia tốc tại hai hàng của dữ liệu, tính từ các vị trí của Horizons. Hàng thứ nhất là ba ngày sau điểm cận nhật tháng 3 năm 2017. Hàng thứ hai là hàng gần Sao Mộc nhất, vào tháng 1 năm 2022.

| Nguồn | 12 tháng 3 năm 2017, $r = 0{,}340$ au | 25 tháng 1 năm 2022, $r = 4{,}098$ au |
| --- | --- | --- |
| Mặt Trời | $5{,}13 \times 10^{-2}$ | $3{,}53 \times 10^{-4}$ |
| Sao Thuỷ | $6{,}19 \times 10^{-9}$ | $8{,}93 \times 10^{-9}$ |
| Sao Kim | $6{,}55 \times 10^{-8}$ | $2{,}75 \times 10^{-8}$ |
| Trái Đất | $2{,}37 \times 10^{-8}$ | $1{,}80 \times 10^{-8}$ |
| Sao Hoả | $2{,}27 \times 10^{-10}$ | $8{,}13 \times 10^{-10}$ |
| Sao Mộc | $2{,}43 \times 10^{-8}$ | $6{,}57 \times 10^{-6}$ |
| Sao Thổ | $5{,}68 \times 10^{-10}$ | $2{,}49 \times 10^{-8}$ |
| Sao Thiên Vương | $1{,}96 \times 10^{-11}$ | $1{,}82 \times 10^{-10}$ |
| Sao Hải Vương | $7{,}46 \times 10^{-12}$ | $1{,}14 \times 10^{-10}$ |
| khí phụt | $1{,}82 \times 10^{-8}$ | $6{,}38 \times 10^{-15}$ |
| tương đối tính | $3{,}52 \times 10^{-9}$ | $3{,}28 \times 10^{-12}$ |

: Các gia tốc của sao chổi 2P/Encke so với Mặt Trời, tính bằng $\mathrm{m/s^2}$, tại hai hàng của bộ dữ liệu horizons-encke. Với một hành tinh, đó là độ lớn của @eq:ode-planet-pull. Khí phụt và tương đối tính là các số hạng của @eq:ode-jets và @eq:ode-gr. {#tbl:ode-pulls}

Ngày 12 tháng 3 năm 2017, Mặt Trời hút mạnh gấp 780 000 lần Sao Kim, hành tinh hút mạnh nhất lúc đó. Khi ấy Sao Kim cách sao chổi 0,40 au, còn Trái Đất cách 0,66 au. Vào tháng 1 năm 2022, Sao Mộc ở cách 0,91 au. Lực hút của nó bằng 1,86 phần trăm lực hút của Mặt Trời, lớn hơn tổng của tất cả các hành tinh khác. Mỗi hành tinh là một lực nhỏ, vậy mà @sec:ode-encke-lab cho thấy bỏ đi bất kì hành tinh nào cũng làm sai số tăng hàng nghìn km.

## Khí phụt

Gần Mặt Trời, băng trên nhân sao chổi thăng hoa thành khí. Khí thoát ra chủ yếu từ phía hướng về Mặt Trời, và đẩy sao chổi như một tên lửa. Marsden, Sekanina và Yeomans [@marsden1973] viết lực đẩy ấy dưới dạng

$$ \mathbf{a}_\mathrm{jet} = g(r)\,\bigl(A_1\hat{\mathbf{r}} + A_2\hat{\mathbf{t}}\bigr), \qquad g(r) = \alpha \left(\frac{r}{r_0}\right)^{-m}\left[1 + \left(\frac{r}{r_0}\right)^{n}\right]^{-k}. $$ {#eq:ode-jets}

Ở đây $\hat{\mathbf{r}}$ hướng ra xa Mặt Trời. Vectơ đơn vị $\hat{\mathbf{t}}$ nằm trong mặt phẳng quỹ đạo, vuông góc với $\hat{\mathbf{r}}$, về phía chuyển động. Hàm $g(r)$ mô tả tốc độ thăng hoa của băng nước. Các hằng số của nó là $r_0 = 2{,}808$ au, $m = 2{,}15$, $n = 5{,}093$ và $k = 4{,}6142$. Hệ số $\alpha = 0{,}1112620426$ làm cho $g(1\ \mathrm{au}) = 1$.

Bên trong $r_0$, $g$ giảm gần như theo $r^{-2{,}15}$. Bên ngoài, ngoặc vuông cắt nó đi rất nhanh, vì ở đó băng hầu như không thăng hoa. Các giá trị $A_1 = 8{,}711928501725 \times 10^{-11}\ \mathrm{au/day^2}$ và $A_2 = 3{,}211550356355 \times 10^{-12}\ \mathrm{au/day^2}$ lấy từ nghiệm quỹ đạo của JPL [@horizons2026]. JPL khớp chúng với các vị trí quan sát được của sao chổi, cùng lúc với quỹ đạo của nó.

Ở 1 au, lực đẩy vào khoảng $1{,}75 \times 10^{-9}\ \mathrm{m/s^2}$. Ngày 12 tháng 3 năm 2017, gần điểm cận nhật, nó là $1{,}82 \times 10^{-8}\ \mathrm{m/s^2}$, bằng $3{,}55 \times 10^{-7}$ lực hút của Mặt Trời. Vào tháng 1 năm 2022, nó yếu đi 2,9 triệu lần. Thành phần theo $\hat{\mathbf{t}}$ làm thay đổi năng lượng của quỹ đạo, và cùng với nó là chu kì.

## Tương đối tính

Thuyết tương đối rộng làm lực hút của Mặt Trời thay đổi chút ít. Tới bậc nhất theo $\mu/(c^2 r)$ và $v^2/c^2$, nó thêm vào số hạng

$$ \mathbf{a}_\mathrm{GR} = \frac{\mu}{c^2 r^3}\left[\left(\frac{4\mu}{r} - v^2\right)\mathbf{r} + 4(\mathbf{r}\cdot\mathbf{v})\,\mathbf{v}\right]. $$ {#eq:ode-gr}

Ở đây $\mathbf{r}$ và $\mathbf{v}$ là vị trí và vận tốc của sao chổi so với Mặt Trời. Như trước, $\mu$ là $GM$ của Mặt Trời, còn $c$ là tốc độ ánh sáng. Công thức coi Mặt Trời là một khối lượng điểm đứng yên. Nó bỏ qua các hiệu chỉnh tương đối tính cho các hành tinh. Ngày 12 tháng 3 năm 2017, số hạng này bằng $6{,}86 \times 10^{-8}$ lực hút của Mặt Trời. Cũng số hạng ấy làm điểm cận nhật của Sao Thuỷ quay 43 giây cung mỗi thế kỉ.

Cả hai lực nhỏ đi vào mô hình như những hàm của vị trí và vận tốc của sao chổi so với Mặt Trời:

```go file=examples/F5/rk4/encke.go region=forces
// Jets returns the push of the gas that the Sun boils off the comet, in the
// model of Marsden, Sekanina and Yeomans (1973) with the parameters of the
// orbit solution of JPL. The push has a part A1 g(r) away from the Sun and a
// part A2 g(r) along the orbit, at right angles to r. The function g(r) is 1
// at about 1 au and falls fast beyond 3 au. r and v are relative to the Sun.
func Jets(r, v [3]float64) [3]float64 {
    const a1, a2 = 8.711928501725e-11, 3.211550356355e-12 // au/day²
    d := math.Sqrt(r[0]*r[0] + r[1]*r[1] + r[2]*r[2])
    q := d / 2.808
    g := 0.1112620426 * math.Pow(q, -2.15) * math.Pow(1+math.Pow(q, 5.093), -4.6142)
    h := cross(r, v)
    t := cross(h, r)
    tn := math.Sqrt(t[0]*t[0] + t[1]*t[1] + t[2]*t[2])
    var a [3]float64
    for i := range 3 {
        a[i] = g * (a1*r[i]/d + a2*t[i]/tn)
    }
    return a
}

// Relativity returns the first correction of general relativity to the pull
// of the Sun, with the parameter mu = GM of the Sun in au³/day²:
// mu/(c² r³) ((4 mu/r - v²) r + 4 (r·v) v).
func Relativity(mu float64, r, v [3]float64) [3]float64 {
    r2 := r[0]*r[0] + r[1]*r[1] + r[2]*r[2]
    d := math.Sqrt(r2)
    v2 := v[0]*v[0] + v[1]*v[1] + v[2]*v[2]
    rv := r[0]*v[0] + r[1]*v[1] + r[2]*v[2]
    s := mu / (C * C * r2 * d)
    var a [3]float64
    for i := range 3 {
        a[i] = s * ((4*mu/d-v2)*r[i] + 4*rv*v[i])
    }
    return a
}

func cross(a, b [3]float64) [3]float64 {
    return [3]float64{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
}
```

Mô hình cộng chúng vào lực hấp dẫn của các vật, chỉ cho sao chổi:

```go file=examples/F5/rk4/encke.go region=model
// Func returns the right side of the equations of motion of the model. The
// comet is the last body of the state.
func (m Model) Func() Func {
    gm := make([]float64, len(m.Bodies))
    for i, b := range m.Bodies {
        gm[i] = gmAU(GM[b])
    }
    pull, c := Gravity(gm), 6*len(gm)
    return func(t float64, y, dy []float64) {
        pull(t, y, dy)
        var r, v [3]float64
        for i := range 3 {
            r[i], v[i] = y[c+i]-y[i], y[c+3+i]-y[3+i]
        }
        var a, b [3]float64
        if m.Jets {
            a = Jets(r, v)
        }
        if m.Relativity {
            b = Relativity(gm[0], r, v)
        }
        for i := range 3 {
            dy[c+3+i] += a[i] + b[i]
        }
    }
}
```

## Mô hình đầy đủ

Hàm kiểm thử `ExampleRun_lab` ở @sec:ode-encke-lab xây dần mô hình với dung sai $10^{-12}$. @tbl:ode-models gom các sai số sau mười năm của nó, cùng với sai số của `ExampleRun`.

| Mô hình | Số bước | Sai số sau 10 năm (km) |
| --- | --- | --- |
| Mặt Trời | 2121 | 42 058 577 |
| Mặt Trời và Sao Mộc | 1618 | 1 446 915 |
| Mặt Trời, Sao Mộc và Sao Thổ | 1425 | 1 448 697 |
| Mặt Trời và tám hành tinh | 6461 | 25 741 |
| thêm khí phụt | 6461 | 1132 |
| thêm tương đối tính | 6461 | 114 |

: Sai số của sao chổi tính được sau mười năm, so với horizons-encke, với bước thích nghi và dung sai $10^{-12}$. {#tbl:ode-models}

Cả tám hành tinh đưa sai số xuống 25 741 km. Khí phụt, nhiều nhất bằng $3{,}55 \times 10^{-7}$ lực hút của Mặt Trời, giảm nó 23 lần, còn 1132 km. Tương đối tính, nhiều nhất bằng $6{,}86 \times 10^{-8}$ lực hút ấy, giảm thêm mười lần, còn 114 km. @fig:ode-comet (a) vẽ ba sai số theo thời gian.

::: figure fig:ode-comet {fig=f5-06-comet width=1}
Sao chổi 2P/Encke với Mặt Trời và tám hành tinh, so với bộ dữ liệu horizons-encke, với dung sai $10^{-12}$. (a) Sai số của vị trí tính được, theo thang logarit. Các đường cong ứng với chỉ có các hành tinh (nét đứt), thêm khí phụt (màu đen), và thêm cả khí phụt lẫn tương đối tính (màu nhấn). Các sai số dưới 1 km bị bỏ đi. Dải tô màu đánh dấu độ bất định của vị trí theo Horizons, từ 100 đến 500 km. (b) Độ lớn các gia tốc của sao chổi so với Mặt Trời tại mỗi hàng của dữ liệu. Đó là lực hút của Mặt Trời, phần đóng góp của Sao Mộc và Sao Kim theo @eq:ode-planet-pull, khí phụt và tương đối tính.
:::

Sai số nhảy vọt tại các điểm cận nhật tháng 6 năm 2020 và tháng 10 năm 2023. Khí phụt và tương đối tính tác dụng chủ yếu ở đó, như @fig:ode-comet (b) cho thấy. Dù vậy, cú nhảy vẫn lớn ngay cả với một sai số sinh ra từ trước. Phần lớn sai số nằm dọc theo quỹ đạo: sao chổi tính được đi trước hoặc đi sau sao chổi thật một chút. Tại điểm cận nhật sao chổi chuyển động với tốc độ 69 km/s, tại điểm viễn nhật là 5,7 km/s. Cùng một độ sớm hay muộn về thời gian thì ở điểm cận nhật thành ra số km gấp 12 lần.

Ở hàng cuối, ngày 30 tháng 12 năm 2026, sao chổi cách Mặt Trời 0,998 au và chuyển động với tốc độ 37 km/s. Sai số 114 km nằm dọc theo quỹ đạo, về phía sau. Sao chổi tính được đến muộn 3,1 s. Khi không có khí phụt và tương đối tính, nó đến sớm 694 s.

114 km tốt tới mức nào? Quỹ đạo của sao chổi được khớp với các quan sát, và bản thân nó cũng có độ bất định. Horizons cho độ bất định của vị trí là từ 96 đến 476 km trong thập kỉ này, ứng với một độ lệch chuẩn. Chương trình khớp với Horizons sát hơn mức Horizons biết về sao chổi. Điều đó kiểm tra chương trình so với mô hình của JPL, chứ không phải so với bầu trời. Bài thực hành ở @sec:ode-encke-lab hỏi trong 114 km đó bao nhiêu đến từ mô hình, và bao nhiêu đến từ các bước.

::: check chk:ode-comet
1. Dùng @tbl:ode-pulls. Vào tháng 1 năm 2022, phần đóng góp của Sao Mộc bằng bao nhiêu phần lực hút của Mặt Trời? Hành tinh nào đứng sau nó?
2. Với $g(1\ \mathrm{au}) = 1$ và 1 au/ngày² $= 20{,}04\ \mathrm{m/s^2}$, tìm lực đẩy của khí phụt theo $\hat{\mathbf{r}}$ ở 1 au, tính bằng $\mathrm{m/s^2}$.
3. Sai số của mô hình đầy đủ sau mười năm là 114 km dọc theo quỹ đạo, nơi sao chổi chuyển động với tốc độ 37 km/s. Sao chổi tính được đến muộn bao lâu? Cùng độ trễ ấy ở điểm cận nhật, với tốc độ 69 km/s, ứng với bao nhiêu km?
:::

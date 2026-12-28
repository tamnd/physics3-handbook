---
title: Quỹ đạo
source: content/F5-computational-physics/07-hamiltonian-integrators/04-ham-orbits.md
source_hash: "cfff2cb9"
translator: agent
reviewed_by: ""
---

Phần mở đầu cho Trái Đất chạy với 32 bước mỗi năm. Phương pháp nhảy cóc giữ kích thước quỹ đạo trong khoảng 0,1 phần trăm quanh 1 au suốt 100 000 năm. Nhưng kích thước chưa phải là tất cả của một quỹ đạo. Một elip còn chỉ theo một hướng, từ Mặt Trời tới điểm cận nhật của nó. Dưới một lực đúng bằng $1/r^2$, hướng ấy không bao giờ đổi. Điểm cận nhật thật của các hành tinh quay chậm, vì các hành tinh khác kéo chúng, và vì thuyết tương đối. Với Sao Thuỷ, thuyết tương đối góp thêm 43 giây cung mỗi thế kỉ [@einstein1915]. Một chương trình đo độ quay như thế không được tự thêm vào một độ quay của riêng nó.

## Sự tuế sai của một quỹ đạo tính được

Phương pháp nhảy cóc giữ hàm Hamilton bóng, chứ không giữ $H$. Hàm bóng khác $H$ những số hạng cỡ $h^2$, như trong @eq:ham-shadow. Vì thế lực mà phương pháp nhảy cóc đi theo không còn đúng bằng $1/r^2$. Dưới một lực như vậy, quỹ đạo không khép kín. Điểm cận nhật của nó quay đi một chút sau mỗi vòng, và độ quay này gọi là *sự tuế sai*.

Để thấy độ quay, ta theo dõi một vectơ chỉ tới điểm cận nhật. Xét một hành tinh có vị trí $\mathbf{q}$ và động lượng $\mathbf{p}$ tính trên một đơn vị khối lượng. Gọi $\ell = q_x p_y - q_y p_x$ là mômen động lượng của nó. Vectơ Laplace-Runge-Lenz là

$$ \mathbf{A} = \Bigl(p_y \ell - \frac{GM\,q_x}{r},\ -p_x \ell - \frac{GM\,q_y}{r}\Bigr). $$ {#eq:ham-lrl}

Vectơ này hướng từ Mặt Trời tới điểm cận nhật, và có độ dài $GM e$. Dưới lực $1/r^2$, nó không đổi (@exr:ham-lrl). Vì vậy góc của $\mathbf{A}$, đọc mỗi vòng một lần, cho ta hướng của điểm cận nhật:

```go file=examples/F5/verlet/verlet.go region=perihelion
```go file=examples/F5/verlet/verlet.go region=perihelion
// Perihelion returns the direction of the perihelion of the orbit through
// (q, p), in radians. It is the angle of the Laplace-Runge-Lenz vector
// (p_y l - GM q_x/r, -p_x l - GM q_y/r), with l = q_x p_y - q_y p_x.
func Perihelion(q, p []float64) float64 {
    l := q[0]*p[1] - q[1]*p[0]
    r := math.Hypot(q[0], q[1])
    return math.Atan2(-p[0]*l-GM*q[1]/r, p[1]*l-GM*q[0]/r)
}
```
```

Bài kiểm tra cho Trái Đất chạy 1000 vòng với ba bước khác nhau. Sau mỗi vòng, nó đọc góc, bỏ đi các bước nhảy $2\pi$, và cộng dồn các độ quay:

```go file=examples/F5/verlet/orbits_test.go region=precession
```go file=examples/F5/verlet/orbits_test.go region=precession
func ExamplePerihelion() {
    fmt.Println("the Earth, 1000 orbits")
    fmt.Println("steps/yr   turn/orbit (rad)   (degrees)   ratio")
    prev := 0.0
    for _, n := range []int{32, 64, 128} {
        w := turn(0.0167, n, 1000)
        fmt.Printf("%8d   %16.4e   %9.3f", n, w, w*180/math.Pi)
        if prev != 0 {
            fmt.Printf("   %.2f", prev/w)
        }
        fmt.Println()
        prev = w
    }
    // Output:
    // the Earth, 1000 orbits
    // steps/yr   turn/orbit (rad)   (degrees)   ratio
    //       32        -5.8398e-02      -3.346
    //       64        -1.5045e-02      -0.862   3.88
    //      128        -3.7432e-03      -0.214   4.02
}
```
```

Mỗi lần bước giảm một nửa, độ quay giảm khoảng 4 lần, dấu hiệu của một sai số bậc $h^2$. Dấu trừ cho biết điểm cận nhật quay lùi, ngược chiều chuyển động của hành tinh. Với 32 bước mỗi năm, điểm cận nhật quay 3,35 độ mỗi năm. Nó quay hết một vòng trong 108 năm. Thế nhưng trong cùng những năm ấy, kích thước quỹ đạo vẫn nằm trong khoảng 0,1 phần trăm quanh 1 au. Phương pháp nhảy cóc giữ năng lượng, và nhờ đó giữ kích thước quỹ đạo. Nó không giữ hướng của quỹ đạo, cũng như nó không giữ pha của dao động tử (@sec:ham-energy).

@fig:ham-orbits (a) vẽ một lần chạy cùng loại, với tâm sai tăng lên 0,3 để thấy rõ hình dạng. Với 32 bước mỗi năm, điểm cận nhật của nó quay 4,45 độ mỗi vòng, tức 133 độ sau 30 vòng.

::: example ex:ham-mercury-step (Bước cho Sao Thuỷ)
Sao Thuỷ có tâm sai 0,2056 và chu kì 0,2408 năm. Cần bao nhiêu bước nhảy cóc mỗi vòng để độ quay tính được của điểm cận nhật nhỏ hơn 1 giây cung mỗi thế kỉ?

*Tính tay.* Một lần chạy với 1024 bước mỗi vòng làm điểm cận nhật quay $-6{,}8014 \times 10^{-5}$ rad mỗi vòng. Độ quay tỉ lệ với $h^2$, nên với $n$ bước mỗi vòng nó bằng $C/n^2$. Ở đây $C = 6{,}8014 \times 10^{-5} \times 1024^2 = 71{,}32$ rad. Một thế kỉ gồm $100/0{,}2408 = 415{,}3$ vòng. Một giây cung bằng $4{,}848 \times 10^{-6}$ rad. Vậy độ quay cho phép là $4{,}848 \times 10^{-6}/415{,}3 = 1{,}167 \times 10^{-8}$ rad mỗi vòng. Khi đó $n^2 \ge 71{,}32/(1{,}167 \times 10^{-8}) = 6{,}11 \times 10^{9}$. Làm tròn lên, $n \ge 78\,200$.

*Tính bằng máy.* `ExamplePerihelion_mercury` chạy 415 vòng với bốn bước khác nhau. Với 256 bước mỗi vòng, điểm cận nhật quay lùi 92 934 giây cung trong một thế kỉ, tức 26 độ. Với 11 900 bước, nó quay lùi 43,15 giây cung, đúng bằng lượng mà thuyết tương đối làm nó quay tới. Với 78 200 bước, nó quay lùi 1,00 giây cung.

*Kiểm tra.* Hằng số $C$ lần lượt ra 71,10, 71,32, 71,34 và 71,34 ở bốn bước. Nó ổn định dần, nên quy luật $C/n^2$ đúng. Một thế kỉ với 78 200 bước mỗi vòng tốn $3{,}2 \times 10^{7}$ bước, vài giây trên một máy tính xách tay.
:::

Ví dụ này cho thấy một lần chạy dài phải để ý điều gì. Trong lần chạy với 11 900 bước mỗi vòng, năng lượng không bao giờ lệch quá $7{,}6 \times 10^{-8}$ giá trị của nó. Thế nhưng điểm cận nhật của nó quay nhanh đúng bằng tốc độ mà thuyết tương đối làm điểm cận nhật thật quay. Một phép kiểm tra chỉ nhìn vào năng lượng sẽ không bao giờ thấy điều này.

## Một bước thay đổi

Một sao chổi trên quỹ đạo có $e = 0{,}9$ chuyển động ở điểm cận nhật nhanh gấp $(1 + e)/(1 - e) = 19$ lần ở điểm viễn nhật. Một bước cố định đủ ngắn cho điểm cận nhật sẽ bị phí trên phần còn lại của quỹ đạo. Chương 6 đã gặp cách chữa: cho bước thay đổi dọc theo quỹ đạo (@sec:ode-adaptive). Với một quỹ đạo, cách chọn tự nhiên là lấy bước tỉ lệ với thang thời gian $r^{3/2}/\sqrt{GM}$. Bài kiểm tra `Example_adaptive` lấy bước $\eta\,r^{3/2}$, với $r$ tại đầu mỗi bước.

| số bước mỗi vòng | bước | sau 1 vòng | sau 10 | sau 100 | sau 1000 |
| --- | --- | --- | --- | --- | --- |
| 1000 | cố định | $-9{,}33 \times 10^{-2}$ | $-9{,}33 \times 10^{-2}$ | $-9{,}33 \times 10^{-2}$ | $-9{,}33 \times 10^{-2}$ |
| 1000 | theo $r$ | $-7{,}43 \times 10^{-6}$ | $-1{,}07 \times 10^{-4}$ | $-7{,}22 \times 10^{-4}$ | $-6{,}52 \times 10^{-3}$ |
| 4000 | cố định | $-6{,}14 \times 10^{-3}$ | $-5{,}76 \times 10^{-3}$ | $-5{,}76 \times 10^{-3}$ | $-5{,}76 \times 10^{-3}$ |
| 4000 | theo $r$ | $-1{,}03 \times 10^{-7}$ | $-1{,}05 \times 10^{-6}$ | $-1{,}05 \times 10^{-5}$ | $-9{,}99 \times 10^{-5}$ |

: Phương pháp nhảy cóc trên một quỹ đạo có $e = 0{,}9$ và $a = 1$ au, xuất phát từ điểm cận nhật. Mỗi ô là $E/E_0 - 1$ sau số vòng đã cho. Bước cố định bằng một năm chia cho số bước. Bước theo $r$ là $\eta r^{3/2}$, với $\eta$ được chọn sao cho một vòng tốn đúng số bước ấy. {#tbl:ham-adaptive}

Hãy đọc bảng từng hàng một. Với 1000 bước mỗi vòng, bước theo $r$ thắng lúc đầu. Sau một vòng, sai số của nó nhỏ hơn trên 12 000 lần. Nhưng sai số ấy tăng tỉ lệ với số vòng: số vòng gấp mười thì sai số cũng gấp khoảng mười. Bước cố định mắc một sai số lớn ở lần qua điểm cận nhật đầu tiên, và sau đó sai số của nó không tăng nữa. Hai hàng với 4000 bước cũng diễn ra như vậy. Với 1000 bước, sai số của bước theo $r$ tăng $6{,}5 \times 10^{-6}$ mỗi vòng. Vậy nó đạt tới mức $9{,}33 \times 10^{-2}$ của bước cố định sau khoảng $9{,}33 \times 10^{-2}/6{,}5 \times 10^{-6} \approx 14\,000$ vòng. @fig:ham-orbits (b) vẽ cả hai sai số theo số vòng.

Vì sao sai số tăng? Bước được chọn theo trạng thái ở đầu của nó. Nếu chạy ngược từ cuối, phương pháp nhảy cóc sẽ chọn bước theo trạng thái ở cuối, và độ dài thu được sẽ khác. Vì thế bước $-h$ không còn hoàn tác bước $h$, và phương pháp không còn khả nghịch. Nó cũng không còn symplectic: một bước có độ dài phụ thuộc vào $q$ thì không giữ diện tích. Định lí về hàm Hamilton bóng ở @sec:ham-energy đòi hỏi bước cố định, mà bước này không cố định. Không có hàm Hamilton bóng thì không gì giữ năng lượng lại, và năng lượng trôi.

Một bước thay đổi vẫn có thể làm tốt hơn. Cách thứ nhất chọn bước theo cả hai đầu cùng lúc, để quy tắc đọc ngược cũng như đọc xuôi. Khi đó phương pháp lại khả nghịch. Trên những quỹ đạo như thế này, chừng ấy đủ để chặn sự trôi năng lượng. Tuy vậy, nói chung nó không cho một hàm Hamilton bóng. Cách thứ hai co giãn thời gian, để một bước cố định theo thời gian mới trở nên ngắn ở điểm cận nhật. Theo thời gian mới, bước là cố định, nên một phương pháp symplectic lại giữ được hàm bóng. Hairer, Lubich và Wanner trình bày cả hai cách [@hairer2006].

::: figure fig:ham-orbits {fig=f5-07-orbits width=1}
Các quỹ đạo với phương pháp nhảy cóc. (a) 30 vòng đầu của một hành tinh có tâm sai 0,3, với 32 bước mỗi năm, quanh Mặt Trời đặt ở gốc toạ độ. Mỗi vòng được vẽ bằng elip tìm từ năng lượng và vectơ $\mathbf{A}$ ở cuối vòng. Các elip giữ gần đúng kích thước, nhưng elip sau quay lùi một chút so với elip trước. Các chấm đánh dấu điểm cận nhật của từng vòng. (b) Sai số tương đối của năng lượng, $|E/E_0 - 1|$, trên một quỹ đạo có $e = 0{,}9$, theo số vòng, trên các trục logarit. Bước cố định (màu đen) mắc sai số trong vòng đầu tiên rồi giữ nguyên. Bước theo $r$ (màu nhấn) bắt đầu nhỏ hơn rất nhiều và tăng tỉ lệ với số vòng. Cả hai đều dùng 1000 bước mỗi vòng. Mỗi điểm là sai số ở cuối một vòng. Những chỗ trũng hẹp của bước cố định là các vòng kết thúc gần điểm cận nhật, nơi năng lượng của nó trở về gần giá trị ban đầu.
:::

::: check chk:ham-orbits
1. Một lần chạy với 64 bước mỗi năm làm điểm cận nhật của Trái Đất quay $-0{,}0150$ rad mỗi vòng. Hãy dự đoán độ quay với 256 bước mỗi năm.
2. Vì sao kích thước của quỹ đạo tính được vẫn đúng trong khi hướng của nó quay?
3. Nêu hai cách cho bước thay đổi dọc theo quỹ đạo mà vẫn chặn được sự trôi năng lượng. Cách nào giữ được hàm Hamilton bóng?
:::

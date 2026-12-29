---
title: Các giếng
source: content/F5-computational-physics/09-boundary-value-problems/04-bvp-wells.md
source_hash: "63356ae4"
translator: agent
reviewed_by: ""
---

Chương trình của @sec:bvp-eigen nhận $V$ bất kì. Mục này thử nó trên ba giếng: giếng vuông, mà Chương 3 đã tìm các mức từ điều kiện khớp, giếng điều hoà, mà các mức đã biết chính xác, và một giếng bậc bốn, không có công thức nào. Mỗi giếng dạy một điều về sai số, và mỗi phép kiểm tra đạt được là một lí do để tin chương trình trên giếng nghiêng, nơi không có phép kiểm tra nào.

## Một bước nhảy của thế

Ở cuối @sec:bvp-eigen, các mức của giếng vuông ra cao hơn 0,2 và 0,7 meV, và sai số chỉ giảm như $h$. Nguyên nhân là giá trị của $V$ tại một thành giếng. Lưới của `Example_tiltedWell` có các điểm ở $\pm 1{,}5$ nm, nằm đúng trên các thành giếng, và ở đó chương trình đã lấy giá trị bên ngoài, 0. Khi đó điểm cuối cùng bên trong giếng là $1{,}5 - h$, và hàm sóng trên lưới cảm thấy giếng kết thúc ở đâu đó giữa điểm ấy và thành giếng, khoảng ở giữa. Vậy lưới thấy một giếng hẹp hơn khoảng $h$, và một giếng hẹp hơn có các mức cao hơn.

Phỏng đoán ấy có thể kiểm tra được. Điều kiện khớp cho mức ứng với mọi bề rộng $w$, và với giếng này $\mathrm{d}E_0/\mathrm{d}w = -0{,}049$ eV/nm. Một giếng hẹp hơn $h = 0{,}0125$ nm hẳn sẽ nâng mức thấp nhất lên khoảng 0,6 meV. Một cách chọn $V$ tốt hơn tại điểm trên thành giếng là trung bình của hai phía, $-v_0/2$, giá trị mà một bước nhảy có ở nửa đường. `Example_jump` thử cả hai, với bước giảm một nửa ba lần, và cũng giải điều kiện khớp cho bề rộng $w - h$:

```go file=examples/F5/eigen/wells_test.go region=jump
// The square well of the LED without the field, on grids whose points fall
// on the walls. On a wall point V takes the value outside, 0, or the mean of
// the two sides, -v0/2.
func Example_jump() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w := 0.5, 3.0
    e0, _ := squareLevels(v0, w, c)
    wall := func(onWall float64) func(float64) float64 {
        return func(z float64) float64 {
            switch d := math.Abs(z) - w/2; {
            case math.Abs(d) < 1e-9:
                return onWall
            case d < 0:
                return -v0
            }
            return 0
        }
    }
    fmt.Printf("matching: %.6f eV\n", e0)
    for _, n := range []int{200, 400, 800, 1600} { // intervals on [-10, 10] nm
        d, e, h := Hamiltonian(wall(0), c, -10, 10, n-1)
        dm, em, _ := Hamiltonian(wall(-v0/2), c, -10, 10, n-1)
        narrow, _ := squareLevels(v0, w-h, c)
        fmt.Printf("h = %.4f nm: V = 0 %+.3e, mean %+.3e eV; width w - h %+.3e eV\n", h,
            Eigenvalue(d, e, 0)-e0, Eigenvalue(dm, em, 0)-e0, narrow-e0)
    }
    // Output:
    // matching: -0.389829 eV
    // h = 0.1000 nm: V = 0 +4.878e-03, mean +1.347e-04 eV; width w - h +5.090e-03 eV
    // h = 0.0500 nm: V = 0 +2.452e-03, mean +3.374e-05 eV; width w - h +2.503e-03 eV
    // h = 0.0250 nm: V = 0 +1.229e-03, mean +8.440e-06 eV; width w - h +1.241e-03 eV
    // h = 0.0125 nm: V = 0 +6.150e-04, mean +2.110e-06 eV; width w - h +6.182e-04 eV
}
```

Với $V = 0$ trên thành giếng, sai số giảm một nửa cùng với bước, và nó bám theo độ dịch của một giếng hẹp hơn $h$, sai khác trong phạm vi 5 phần trăm ở $h = 0{,}1$ nm và trong phạm vi 1 phần trăm từ $h = 0{,}025$ nm trở đi. Với giá trị trung bình, sai số bị chia cho 4 sau mỗi lần chia đôi, từ $1{,}3 \times 10^{-4}$ xuống $2{,}1 \times 10^{-6}$ eV, và ở $h = 0{,}0125$ nm nó chỉ bằng 1/290 sai số khi $V = 0$. Bước nhảy không biến mất. Đạo hàm bậc hai của hàm sóng vẫn nhảy bậc tại thành giếng. Nhưng với giá trị trung bình, các sai số ở hai phía thành giếng triệt tiêu nhau ở bậc một, và phần còn lại giảm như $h^2$, giống sai số của một thế trơn.

::: figure fig:bvp-jump {fig=f5-09-jump width=1}
Mức thấp nhất của giếng vuông của LED khi không có điện trường, rộng 3 nm và sâu 0,5 eV, trên các lưới có điểm nằm trên các thành giếng. (a) Thế gần thành giếng ở 1,5 nm trên một lưới có bước $h$: tại điểm trên thành giếng, $V$ lấy hoặc giá trị bên ngoài, 0 (vòng tròn rỗng), hoặc giá trị trung bình, $-0{,}25$ eV (chấm màu nhấn). Đường mảnh cho thấy nơi lưới với $V = 0$ trên thành giếng dường như kết thúc, ở giữa điểm cuối cùng bên trong và thành giếng. (b) Sai số của mức theo $h$, trên các thang logarit: với $V = 0$ trên thành giếng (vòng tròn rỗng), với giá trị trung bình (chấm màu nhấn), và độ dịch của một giếng hẹp hơn $h$ theo điều kiện khớp (nét đứt). Sai số thứ nhất giảm như $h$, sai số thứ hai giảm như $h^2$.
:::

Bài học này vượt ra ngoài các giếng. Một công thức sai phân hữu hạn giả định một hàm trơn, và số hạng sai số của nó chứa một đạo hàm bậc cao. Ở nơi các hệ số nhảy bậc, số hạng ấy lớn, và bậc của phương pháp có thể tụt xuống. Hãy đặt bước nhảy tại một điểm lưới và cho nó giá trị trung bình, hoặc đặt nó ở chính giữa hai điểm. Cách nào cũng giữ được bậc $h^2$, dù ở đây cách thứ hai có hằng số lớn hơn: khi cả hai thành giếng nằm chính giữa hai điểm, sai số của mức thấp nhất là $-3{,}1 \times 10^{-6}$ eV ở $h = 0{,}0125$ nm, so với $+2{,}1 \times 10^{-6}$ eV khi dùng giá trị trung bình.

## Giếng điều hoà

Giếng điều hoà @eq:bvp-harmonic, $-\psi'' + x^2\psi = \varepsilon\psi$ theo đơn vị riêng của nó, có các mức $\varepsilon = 2n + 1$, tức là $E = (n + \tfrac12)\hbar\omega$. Thế của nó trơn, nên sai số của lưới hẳn sẽ giảm như $h^2$, và độ lớn của sai số có thể tìm được như với hộp.

Sai phân bậc hai của @eq:drv-second là $\psi'' + (h^2/12)\,\psi'''' + O(h^4)$. Vậy ma trận tác dụng như toán tử $-\mathrm{d}^2/\mathrm{d}x^2 - (h^2/12)\,\mathrm{d}^4/\mathrm{d}x^4 + x^2$, khác toán tử thật một số hạng nhỏ. Ở bậc một, một thay đổi nhỏ của một toán tử làm dịch một giá trị riêng một lượng bằng trung bình của thay đổi ấy trên hàm riêng đã chuẩn hoá, như Tập Q2 cho thấy. Hai lần tích phân từng phần biến trung bình của $\psi\psi''''$ thành trung bình của $\psi''^2$:
$$ \varepsilon_n^{(h)} - \varepsilon_n \approx -\frac{h^2}{12}\int_{-\infty}^{\infty} \psi_n''(x)^2\,\mathrm{d}x . $$ {#eq:bvp-level-error}
Với hộp, khi $\psi = \sqrt 2 \sin k\pi x$, tích phân bằng $(k\pi)^4$, và @eq:bvp-level-error lại chính là @eq:bvp-box-error. Với trạng thái cơ bản của giếng điều hoà, $\psi_0 = \pi^{-1/4}e^{-x^2/2}$ và $\psi_0'' = (x^2 - 1)\psi_0$. Trung bình của $x^2$ và $x^4$ theo $\psi_0^2$ là $\tfrac12$ và $\tfrac34$, nên tích phân bằng $\tfrac34 - 2 \cdot \tfrac12 + 1 = \tfrac34$, và sai số là $-h^2/16$.

::: example ex:bvp-harmonic-six (Trạng thái cơ bản của giếng điều hoà đến sáu chữ số)
Tìm mức thấp nhất của giếng điều hoà trên một lưới đến sáu chữ số, tức là với sai số dưới $5 \times 10^{-7}$.

*Ước lượng.* Sai số là $-h^2/16$. Để nó nhỏ hơn $5 \times 10^{-7}$, cần $h \le \sqrt{8 \times 10^{-6}} = 0{,}0028$. Từ $-6$ đến 6, đó là 4242 điểm, vẫn là một việc nhanh với phép đếm. Nhưng ta biết sai số có dạng $c\,h^2 + O(h^4)$, nên bước Richardson của @sec:drv-richardson hẳn sẽ làm tốt hơn nhiều từ hai lưới thưa: bốn lần mức trên $h/2$, trừ đi mức trên $h$, tất cả chia cho 3.

*Lời giải.* `Example_harmonicGrid` đặt giếng lên các lưới từ $-6$ đến 6, với $\psi = 0$ ở cả hai đầu:

```go file=examples/F5/eigen/wells_test.go region=harmonic
// The ground level of the harmonic well -ψ" + x²ψ = εψ, whose levels are
// ε = 2n + 1, on grids from -6 to 6 with the step h.
func Example_harmonicGrid() {
    v := func(x float64) float64 { return x * x }
    eps := func(h float64) float64 {
        d, e, _ := Hamiltonian(v, 1, -6, 6, int(math.Round(12/h))-1)
        return Eigenvalue(d, e, 0)
    }
    for _, h := range []float64{0.1, 0.05, 0.025} {
        fmt.Printf("h = %.3f: %.9f, error %.3e, -h^2/16 = %.3e\n", h, eps(h), eps(h)-1, -h*h/16)
    }
    r := (4*eps(0.05) - eps(0.1)) / 3
    fmt.Printf("Richardson from 0.1 and 0.05: %.9f\n", r)
    fmt.Printf("h = 0.0025: %.9f\n", eps(0.0025))
    // Output:
    // h = 0.100: 0.999374609, error -6.254e-04, -h^2/16 = -6.250e-04
    // h = 0.050: 0.999843726, error -1.563e-04, -h^2/16 = -1.563e-04
    // h = 0.025: 0.999960936, error -3.906e-05, -h^2/16 = -3.906e-05
    // Richardson from 0.1 and 0.05: 1.000000098
    // h = 0.0025: 0.999999609
}
```

*Kiểm tra.* Các sai số khớp với $-h^2/16$ đến ba chữ số ở $h = 0{,}025$, và chúng bị chia cho 4,00 sau mỗi lần chia đôi. Lưới 4799 điểm với $h = 0{,}0025$ cho 0,9999996, sai số $3{,}9 \times 10^{-7}$, vậy là sáu chữ số. Bước Richardson từ $h = 0{,}1$ và $0{,}05$, các lưới 119 và 239 điểm, cho 1,0000001, sai số $1{,}0 \times 10^{-7}$, từ số điểm chỉ bằng một phần mười ba, tính cả hai lưới. Hai đầu ở $\pm 6$ không ảnh hưởng ở mức này: ở đó $\psi_0^2$ bằng $e^{-36} \approx 2 \times 10^{-16}$ lần giá trị đỉnh của nó.
:::

Với các trạng thái kích thích, tích phân tăng lên: nó bằng $\tfrac34(2n^2 + 2n + 1)$, nên mức 3 có sai số gấp 25 lần mức thấp nhất. @exr:bvp-harmonic-p4 yêu cầu bạn kiểm tra điều này. Đây lại là hộp dưới một dạng khác: mức càng cao, hàm sóng của nó dao động càng nhanh, và nó càng có ít điểm trên mỗi lần dao động.

## Một giếng bậc bốn

Làm các thành giếng dốc hơn: $-\psi'' + x^4\psi = \varepsilon\psi$. Không có công thức nào cho các mức này, nhưng cùng ma trận ấy cho được chúng, và bước Richardson cho các chữ số:

```go file=examples/F5/eigen/wells_test.go region=quartic
// The levels of the quartic well -ψ" + x⁴ψ = εψ, which has no formula, on
// grids from -5 to 5, with Richardson's step from h to h/2.
func Example_quartic() {
    v := func(x float64) float64 { return x * x * x * x }
    lev := func(h float64, k int) float64 {
        d, e, _ := Hamiltonian(v, 1, -5, 5, int(math.Round(10/h))-1)
        return Eigenvalue(d, e, k)
    }
    for k := 0; k < 4; k++ {
        a, b := lev(0.01, k), lev(0.005, k)
        wkb := math.Pow((float64(k)+0.5)*math.Pi/1.748038, 4.0/3)
        fmt.Printf("n = %d: h = 0.01 %.7f, 0.005 %.7f, Richardson %.9f; WKB %.4f\n", k, a, b, (4*b-a)/3, wkb)
    }
    // Output:
    // n = 0: h = 0.01 1.0603503, 0.005 1.0603591, Richardson 1.060362090; WKB 0.8671
    // n = 1: h = 0.01 3.7995882, 0.005 3.7996518, Richardson 3.799673030; WKB 3.7519
    // n = 2: h = 0.01 7.4554110, 0.005 7.4556262, Richardson 7.455697939; WKB 7.4140
    // n = 3: h = 0.01 11.6440720, 0.005 11.6445771, Richardson 11.644745514; WKB 11.6115
}
```

Bốn mức đầu tiên là 1,0603621, 3,7996730, 7,4556979 và 11,644746. Mỗi giá trị Richardson khớp với một lần chạy ở $h = 0{,}001$, ngoại suy theo cùng cách, trong phạm vi $3 \times 10^{-9}$. Những con số như vậy cần được kiểm tra với một thứ khác, và ở đây có hai phép kiểm tra. Thứ nhất là khoảng cách giữa các mức: các mức của hộp tăng như $n^2$, các mức của giếng điều hoà tăng như $n$, còn các mức của giếng bậc bốn, mà thành giếng dốc hơn giếng điều hoà và thoải hơn hộp, tăng như $n^{4/3}$: $\varepsilon_3/\varepsilon_2 = 1{,}562$, so với $(3{,}5/2{,}5)^{4/3} = 1{,}566$, như @exr:bvp-quartic-scale (c) tính ra. Thứ hai là quy tắc cũ của Bohr và Sommerfeld, đòi diện tích dưới động lượng, $\int\sqrt{\varepsilon - x^4}\,\mathrm{d}x$ giữa hai điểm quay lui, bằng $(n + \tfrac12)\pi$. Với $x = \varepsilon^{1/4}u$, diện tích ấy là $1{,}748038\,\varepsilon^{3/4}$, nên
$$ \varepsilon_n \approx \left[\frac{(n + \tfrac12)\pi}{1.748038}\right]^{4/3} . $$ {#eq:bvp-quartic-wkb}
Nó cho 0,8671, 3,7519, 7,4140 và 11,6115, thấp hơn 18 phần trăm với mức thấp nhất và 0,3 phần trăm với mức 3. Quy tắc càng đúng khi hàm sóng dao động càng nhiều. Vậy nó kiểm tra các mức cao, nơi lưới yếu nhất, còn lưới kiểm tra các mức thấp, nơi quy tắc yếu nhất.

::: figure fig:bvp-wells {fig=f5-09-wells width=1}
Giếng điều hoà và giếng bậc bốn theo đơn vị riêng của chúng. (a) Sai số của mức thấp nhất của giếng điều hoà theo bước $h$, trên các thang logarit: lưới (chấm màu nhấn) nằm trên đường $h^2/16$ (nét đứt), và bước Richardson từ $h$ và $h/2$ (hình vuông). (b) Giếng bậc bốn $x^4$ với bốn mức thấp nhất tìm từ lưới, mỗi hàm sóng được vẽ quanh mức của nó, và các mức của giếng điều hoà $x^2$ (nét đứt, bên phải), 1, 3, 5 và 7.
:::

Ba giếng cho thấy một phép kiểm tra đi được bao xa. Giếng vuông kiểm tra các thành của giếng nghiêng, vốn có cùng những bước nhảy. Giếng điều hoà kiểm tra chương trình trên một thế trơn, với sai số tuân theo @eq:bvp-level-error. Giếng bậc bốn không có phép kiểm tra riêng nào ngoài dạng của phổ và một quy tắc đúng trong một giới hạn. Giếng nghiêng được dựng từ một giếng vuông với một độ nghiêng trơn, nên chương trình của nó đã qua mọi phép thử áp dụng được cho nó.

::: check chk:bvp-wells
1. Một lưới đặt điểm trên thành giếng ở giá trị bên ngoài giếng, với $h = 0{,}05$ nm. Nó nâng mức thấp nhất của giếng LED lên khoảng bao nhiêu, khi $\mathrm{d}E_0/\mathrm{d}w = -0{,}049$ eV/nm?
2. Dùng @eq:bvp-level-error để tìm sai số của mức thấp nhất của hộp trên 10 điểm, với $h = 1/11$. So sánh nó với sai số mà `Example_boxError` in ra.
3. Bước Richardson lấy $(4a - b)/3$ từ mức $a$ trên $h/2$ và mức $b$ trên $h$. Áp dụng nó cho 0,999374609 và 0,999843726.
:::

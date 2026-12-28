---
title: Phương pháp nhảy cóc
source: content/F5-computational-physics/07-hamiltonian-integrators/02-ham-leapfrog.md
source_hash: "5f3e7147"
translator: agent
reviewed_by: ""
---

Phương pháp Euler dời $q$ và $p$ cùng một lúc, mỗi đại lượng theo độ dốc của nó ở đầu bước. Hai lần dời gộp lại làm mặt phẳng pha bị giãn ra. Nếu dời lần lượt từng đại lượng một thì diện tích được giữ nguyên.

## Cú hích và bước trôi

Năng lượng @eq:ham-energy là một tổng, $H = T(p) + V(q)$, với $T = p^2/2$. Mỗi phần, tách riêng ra, là một hàm Hamilton mà chuyển động của nó giải đúng được:

- Khi chỉ có $H = V(q)$, @eq:ham-equations cho $\dot q = 0$ và $\dot p = a(q)$. Vị trí đứng yên nên lực không đổi. Sau thời gian $h$, trạng thái là $(q,\ p + h\,a(q))$. Đó là một *cú hích*.
- Khi chỉ có $H = T(p)$, ta được $\dot p = 0$ và $\dot q = p$. Sau thời gian $h$, trạng thái là $(q + h\,p,\ p)$. Đó là một *bước trôi*.

Cú hích và bước trôi đều là chuyển động đúng của một hàm Hamilton, nên mỗi cái đều giữ diện tích. Ma trận của chúng cho thấy ngay điều đó. Cú hích có ma trận $\begin{pmatrix} 1 & 0 \\ h\,a'(q) & 1 \end{pmatrix}$, còn bước trôi có ma trận $\begin{pmatrix} 1 & h \\ 0 & 1 \end{pmatrix}$. Cả hai đều có định thức bằng 1. Mỗi cái là một *phép trượt*: nó đẩy mọi điểm dọc theo một trục, một đoạn chỉ phụ thuộc vào toạ độ kia.

Định thức của tích các ma trận bằng tích các định thức. Vì vậy mọi chuỗi cú hích và bước trôi đều có định thức 1 tại mọi điểm. Mọi bước dựng từ cú hích và bước trôi đều là một phương pháp tích phân symplectic.

## Phương pháp Euler symplectic

Chuỗi ngắn nhất là một cú hích rồi đến một bước trôi:

$$ p_{n+1} = p_n + h\,a(q_n), \qquad q_{n+1} = q_n + h\,p_{n+1}. $$ {#eq:ham-symplectic-euler}

Đây là phương pháp *Euler symplectic*. Nó khác @eq:ham-euler ở đúng một chỗ: bước trôi dùng động lượng mới. Bậc của nó vẫn là 1. Với dao động tử, cú hích cho $p - hq$. Bước trôi sau đó cho $q + h(p - hq) = (1 - h^2)q + hp$. Vậy ma trận là $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$, với định thức $1 - h^2 + h^2 = 1$.

## Phương pháp nhảy cóc

Tách cú hích làm hai nửa, một nửa trước bước trôi và một nửa sau:

$$ p_{n+1/2} = p_n + \tfrac{h}{2}\,a(q_n), \qquad q_{n+1} = q_n + h\,p_{n+1/2}, \qquad p_{n+1} = p_{n+1/2} + \tfrac{h}{2}\,a(q_{n+1}). $$ {#eq:ham-leapfrog}

Đây là phương pháp *nhảy cóc*. Bước của nó đối xứng: đọc từ cuối lên cũng giống như đọc từ đầu xuống. Chạy nó với bước $-h$ từ $(q_{n+1}, p_{n+1})$ thì ta trở về $(q_n, p_n)$. Một mục sau của chương dùng tính chất này để chạy phương pháp nhảy cóc ngược thời gian.

Có thể bỏ nửa bước đi. Thay $p_{n+1/2}$ vào bước trôi, rồi cộng hai nửa cú hích lại. Kết quả là

$$ q_{n+1} = q_n + h\,p_n + \tfrac{h^2}{2}\,a(q_n), \qquad p_{n+1} = p_n + \tfrac{h}{2}\bigl(a(q_n) + a(q_{n+1})\bigr). $$ {#eq:ham-velocity-verlet}

Dạng này gọi là *Verlet vận tốc*. Cũng có thể khử động lượng, và ta được dạng thứ ba:

$$ q_{n+1} - 2q_n + q_{n-1} = h^2\,a(q_n). $$ {#eq:ham-stormer}

Các bước như sau:

- Bước trôi của bước thứ $n$ cho $q_{n+1} - q_n = h\,p_{n+1/2}$.
- Bước trôi của bước liền trước cho $q_n - q_{n-1} = h\,p_{n-1/2}$.
- Nửa cú hích kết thúc bước liền trước và nửa cú hích mở đầu bước thứ $n$ dùng cùng một lực $a(q_n)$. Gộp lại, chúng cho $p_{n+1/2} - p_{n-1/2} = h\,a(q_n)$.
- Lấy dòng thứ nhất trừ dòng thứ hai, rồi thay dòng thứ ba vào.

Vế trái của @eq:ham-stormer bằng $h^2$ nhân với sai phân trung tâm của $\ddot q$. Vậy dạng thứ ba nói rằng: sai phân cấp hai của các vị trí bằng $h^2$ nhân với gia tốc. Năm 1907, Carl Størmer dùng nó, cùng những biến thể bậc cao hơn, để theo các hạt mang điện trong từ trường của Trái Đất [@hairer2003]. Năm 1967, Loup Verlet dùng nó để theo 864 nguyên tử argon [@verlet1967]. Cái tên nhảy cóc đến từ các nửa bước: vị trí nằm ở các bước nguyên, động lượng nằm ở các nửa bước, và đại lượng này nhảy qua đại lượng kia.

Ba điều khiến phương pháp nhảy cóc là bước dành cho các lần chạy dài [@hairer2003]:

- *Bậc 2.* Theo chuỗi Taylor, $q(t + h) - 2q(t) + q(t - h) = h^2\ddot q + \tfrac{1}{12}h^4\,q^{(4)} + O(h^6)$. Vậy ở mỗi bước, @eq:ham-stormer lệch khỏi chuyển động đúng một số hạng cỡ $h^4$. Sai số tại một thời điểm cố định có cỡ $h^2$ (@exr:ham-leapfrog-order).
- *Mỗi bước một lần tính lực.* Nửa cú hích kết thúc một bước và nửa cú hích mở đầu bước sau dùng cùng một lực. Chạy $n$ bước chỉ cần $n + 1$ lần tính lực.
- *Symplectic.* Nó là một chuỗi gồm cú hích, bước trôi và cú hích.

Mã Go viết @eq:ham-leapfrog đúng như nó được viết ra. `Run` đi nhiều bước theo dạng Verlet vận tốc, mỗi bước một lần tính lực:

```go file=examples/F5/verlet/verlet.go region=leapfrog
// Leapfrog kicks p for half a step, drifts q for a whole step with the new
// p, and kicks p for the other half with the force at the new q.
func Leapfrog(acc Accel, q, p []float64, h float64) {
    a := make([]float64, len(q))
    acc(q, a)
    for i := range p {
        p[i] += h / 2 * a[i]
    }
    for i := range q {
        q[i] += h * p[i]
    }
    acc(q, a)
    for i := range p {
        p[i] += h / 2 * a[i]
    }
}
```

```go file=examples/F5/verlet/verlet.go region=run
// Run takes n leapfrog steps in place. The half kick that ends one step and
// the half kick that starts the next use the same force, so each step costs
// one evaluation of the acceleration. This form is velocity Verlet.
func Run(acc Accel, q, p []float64, h float64, n int) {
    a := make([]float64, len(q))
    acc(q, a)
    for k := 0; k < n; k++ {
        for i := range p {
            p[i] += h / 2 * a[i]
        }
        for i := range q {
            q[i] += h * p[i]
        }
        acc(q, a)
        for i := range p {
            p[i] += h / 2 * a[i]
        }
    }
}
```

## Ma trận của một bước

Với dao động tử, $a(q) = -q$ và mỗi bước là tuyến tính. Bước được xác định hoàn toàn bởi ma trận của nó. Đi theo ba phần của @eq:ham-leapfrog, xuất phát từ $(q, p)$:

- Nửa cú hích cho $p - \tfrac{h}{2}q$.
- Bước trôi cho $q_{n+1} = q + h\bigl(p - \tfrac{h}{2}q\bigr) = \bigl(1 - \tfrac{h^2}{2}\bigr)q + hp$.
- Nửa cú hích thứ hai trừ đi $\tfrac{h}{2}q_{n+1}$. Ta được $p_{n+1} = -h\bigl(1 - \tfrac{h^2}{4}\bigr)q + \bigl(1 - \tfrac{h^2}{2}\bigr)p$.

Vậy ma trận của một bước là

$$ M = \begin{pmatrix} 1 - h^2/2 & h \\ -h\,(1 - h^2/4) & 1 - h^2/2 \end{pmatrix}. $$ {#eq:ham-leapfrog-matrix}

Định thức của nó là $(1 - h^2/2)^2 + h^2(1 - h^2/4)$. Khai triển ra: $1 - h^2 + h^4/4 + h^2 - h^4/4 = 1$, với mọi $h$.

::: example ex:ham-matrix (Ma trận của một bước)
Tìm ma trận của phương pháp Euler, phương pháp Euler symplectic và phương pháp nhảy cóc trên dao động tử, với $h = 0{,}5$, cùng các định thức của chúng.

*Bằng tay.* Thay $h = 0{,}5$ vào ba ma trận:

- phương pháp Euler: $\begin{pmatrix} 1 & 0{,}5 \\ -0{,}5 & 1 \end{pmatrix}$, với định thức $1 + 0{,}25 = 1{,}25$;
- Euler symplectic: $\begin{pmatrix} 0{,}75 & 0{,}5 \\ -0{,}5 & 1 \end{pmatrix}$, với định thức $0{,}75 + 0{,}25 = 1$;
- nhảy cóc: $\begin{pmatrix} 0{,}875 & 0{,}5 \\ -0{,}46875 & 0{,}875 \end{pmatrix}$, với định thức $0{,}765625 + 0{,}234375 = 1$.

*Bằng máy tính.* `Matrix` đi một bước từ $(1, 0)$ và một bước từ $(0, 1)$. Hai kết quả là hai cột của ma trận:

```go file=examples/F5/verlet/verlet.go region=matrix
// Oscillator is the acceleration -q of the oscillator H = (p² + q²)/2.
func Oscillator(q, a []float64) {
    for i := range q {
        a[i] = -q[i]
    }
}

// Matrix returns the matrix of one step of m on the oscillator. Its columns
// are the images of the states (q, p) = (1, 0) and (0, 1).
func Matrix(m Method, h float64) [2][2]float64 {
    var out [2][2]float64
    for j, s := range [2][2]float64{{1, 0}, {0, 1}} {
        q, p := []float64{s[0]}, []float64{s[1]}
        m(Oscillator, q, p, h)
        out[0][j], out[1][j] = q[0], p[0]
    }
    return out
}

// Det returns the determinant of a 2 by 2 matrix.
func Det(m [2][2]float64) float64 {
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]
}
```

```go file=examples/F5/verlet/verlet_test.go region=matrix
func ExampleMatrix() {
    for _, c := range []struct {
        name string
        m    Method
    }{{"Euler", Euler}, {"symplectic Euler", SymplecticEuler}, {"leapfrog", Leapfrog}} {
        m := Matrix(c.m, 0.5)
        fmt.Printf("%-16s  [%8.5f %8.5f]  det %.5f\n", c.name, m[0][0], m[0][1], Det(m))
        fmt.Printf("%-16s  [%8.5f %8.5f]\n", "", m[1][0], m[1][1])
    }
    // Output:
    // Euler             [ 1.00000  0.50000]  det 1.25000
    //                   [-0.50000  1.00000]
    // symplectic Euler  [ 0.75000  0.50000]  det 1.00000
    //                   [-0.50000  1.00000]
    // leapfrog          [ 0.87500  0.50000]  det 1.00000
    //                   [-0.46875  0.87500]
}
```

*Kiểm tra.* Mã cho kết quả trùng với tính tay đến mọi chữ số được in. Phương pháp Euler làm diện tích tăng 25 phần trăm mỗi bước. Với $h = 0{,}5$, một chu kì gồm $2\pi/0{,}5 = 12{,}6$ bước, nên sau một chu kì diện tích tăng $1{,}25^{12{,}6} = 16{,}5$ lần. Hai phương pháp symplectic giữ đúng diện tích, dù bước dài bao nhiêu.
:::

@fig:ham-maps theo một hình vuông nhỏ gồm các trạng thái đi quanh dao động tử. Phương pháp Euler làm nó loang dần ra ngoài. Hai phương pháp symplectic mang nó đi một vòng mà diện tích không đổi.

::: figure fig:ham-maps {fig=f5-07-maps width=1 interactive=ham-phase-area}
Một hình vuông cạnh 0,4 có tâm tại $q = 1$, $p = 0$, được mang đi quanh dao động tử bằng 21 bước với $h = 0{,}3$, chừng một chu kì. Cứ 3 bước hình vuông được vẽ một lần. Đường tròn là đường đi đúng của tâm hình vuông. (a) Phương pháp Euler: hình vuông lớn lên $1{,}09$ lần sau mỗi bước, tổng cộng 6,11 lần. (b) Euler symplectic: diện tích giữ nguyên 0,16, và hình vuông đi theo một elip nghiêng. (c) Nhảy cóc: diện tích giữ nguyên 0,16, và hình vuông đi theo một đường sát đường tròn.
:::

Ma trận cũng cho biết bước ổn định dài nhất. Vết của nó là $2 - h^2$ và định thức là 1. Vì vậy hai trị riêng $\lambda$ của nó là nghiệm của $\lambda^2 - (2 - h^2)\lambda + 1 = 0$, và tích của chúng bằng 1. Có hai trường hợp:

- Nếu $h < 2$ thì $|2 - h^2| < 2$, và các trị riêng là $e^{\pm i\theta}$ với $\cos\theta = 1 - h^2/2$. Mỗi bước quay trạng thái một góc $\theta$ trên một elip. Không có gì lớn lên.
- Nếu $h > 2$ thì các trị riêng là số thực, và một trong hai có độ lớn lớn hơn 1. Trạng thái lớn lên sau mỗi bước.

Với dao động tử có tần số góc $\omega$, phương pháp nhảy cóc ổn định khi $h < 2/\omega$. Trong khoảng đó nó vẫn sai về pha. Sau một bước, chuyển động đúng quay một góc $h$, còn phương pháp nhảy cóc quay một góc $\theta$. Với $h = 0{,}5$ ta có $\theta = \arccos 0{,}875 = 0{,}50536$, nên dao động tử tính ra chạy nhanh 1,07 phần trăm. Với bước ngắn, $\theta \approx h(1 + h^2/24)$. Với 64 bước mỗi chu kì, phương pháp nhảy cóc chạy nhanh 0,040 phần trăm.

::: check chk:ham-leapfrog
1. Đi một bước nhảy cóc cho dao động tử từ $(1, 0)$ với $h = 0{,}5$. Sau bước đó $q^2 + p^2$ bằng bao nhiêu?
2. `Run` tính lực bao nhiêu lần cho 1000 bước?
3. Một dao động tử có $\omega = 10\ \mathrm{s^{-1}}$. Bước ổn định dài nhất của phương pháp nhảy cóc là bao nhiêu?
:::

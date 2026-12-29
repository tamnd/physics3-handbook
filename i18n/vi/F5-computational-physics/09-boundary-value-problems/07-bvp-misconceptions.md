---
title: Những quan niệm sai
source: content/F5-computational-physics/09-boundary-value-problems/07-bvp-misconceptions.md
source_hash: "0bb7fafd"
translator: agent
reviewed_by: ""
---

Ba quan niệm sai về các mức và các mode mà một chương trình tìm ra, mỗi quan niệm kèm theo bằng chứng bác bỏ nó.

::: misconception mis:bvp-lowest (Giá trị riêng thấp nhất của ma trận luôn là trạng thái cơ bản)
Nó là trạng thái cơ bản của bài toán mà chương trình được giao, và bài toán ấy gồm cả các bức tường của lưới. Đặt điện trường 1,2 MV/cm của @sec:bvp-eigen lên toàn bộ lưới từ $-10$ đến 10 nm, thay vì chỉ lên giếng. `Example_spurious` tìm thấy giá trị riêng thấp nhất ở $-0{,}861$ eV, với electron của nó ở $\langle z \rangle = -8{,}1$ nm, bị giữ sát đầu lưới, nơi độ nghiêng đã kéo $V$ xuống $-1{,}2$ eV. Giá trị kế tiếp nằm ở $-6{,}7$ nm. Chỉ giá trị thứ ba, $-0{,}433$ eV ở $-1{,}4$ nm, mới là electron trong giếng:

```go file=examples/F5/eigen/wells_test.go region=spurious
// The well of the LED with the field of 1.2 MV/cm laid over the whole box
// from -10 to 10 nm instead of only the well. The lowest eigenvalues belong
// to states held against the wall of the box at -10 nm, where the tilt has
// brought V below the floor of the well; <z> tells where each state sits.
func Example_spurious() {
    c := Hbar * Hbar / (2 * 0.18 * ElectronM) / ElectronV * 1e18 // eV nm²
    v0, w, f := 0.5, 3.0, 1.2
    v := func(z float64) float64 {
        u := 0.1 * f * z
        if math.Abs(z) < w/2 {
            u -= v0
        }
        return u
    }
    d, e, h := Hamiltonian(v, c, -10, 10, 3999)
    for k := 0; k < 4; k++ {
        lam := Eigenvalue(d, e, k)
        psi := Vector(d, e, lam)
        z := 0.0
        for i, p := range psi {
            z += p * p * (-10 + float64(i+1)*h)
        }
        fmt.Printf("level %d: %.4f eV, <z> = %+.2f nm\n", k, lam, z)
    }
    // Output:
    // level 0: -0.8610 eV, <z> = -8.12 nm
    // level 1: -0.6073 eV, <z> = -6.70 nm
    // level 2: -0.4326 eV, <z> = -1.42 nm
    // level 3: -0.3915 eV, <z> = -4.83 nm
}
```

Dời đầu lưới tới $-15$ nm, hai trạng thái ở đầu lưới giảm 0,6 eV, trong khi trạng thái của giếng chỉ dịch 5 meV và vẫn nằm trong giếng. Trong LED, điện trường bên ngoài giếng thường được coi là yếu hơn nhiều, một phần bị các điện tích của GaN pha tạp chắn bớt, nên các trạng thái ở đầu lưới là do mô hình sinh ra, không có thật. Hãy kiểm tra xem mỗi trạng thái nằm ở đâu, và nó có dịch chuyển khi hai đầu lưới dịch chuyển hay không.
:::

::: misconception mis:bvp-more-levels (Một lưới mịn hơn tìm được nhiều mức thật hơn)
Một lưới $N$ điểm có $N$ giá trị riêng, nên một lưới mịn hơn có nhiều giá trị riêng hơn. Nhưng số mức liên kết do vật lí quyết định. Giếng vuông của LED giữ hai mức, và `Count` tìm thấy 2 giá trị riêng dưới 0 trên 3999 điểm, và vẫn là 2 trên 7999 điểm. Mọi giá trị riêng khác là các sóng dừng giữa hai đầu lưới (@sec:bvp-eigen), hoặc các mức có quá ít điểm trên một bước sóng để có thể đúng (@fig:bvp-box). Một lưới mịn hơn làm cho các mức nó có chính xác hơn. Nó không làm cho nhiều mức hơn trở thành mức thật.
:::

::: misconception mis:bvp-growth (Phương pháp bắn thất bại khi nghiệm tăng lên)
Trong giếng điều hoà, các độ lệch lên tới hàng triệu, vậy mà `Levels` vẫn tìm được các mức trong phạm vi $2 \times 10^{-8}$ (@sec:bvp-shooting), vì nó chỉ cần dấu của độ lệch. Các phát bắn của dầm tăng như $\cosh b$, và định thức của chúng vẫn cho các mode đến bảy chữ số hoặc hơn (@sec:bvp-beam). Sự tăng lên chỉ gây hại khi nghiệm tăng lấn át nghiệm cần tìm khoảng $10^{16}$ lần, giới hạn của một số float64, trước khi tới đầu xa. Khi đó giá trị cuối không còn chữ số nào của điểm xuất phát, và không cách ngắm nào sửa được. Cách chữa là bắn từ cả hai đầu và khớp ở giữa, như Hartree đã làm.
:::

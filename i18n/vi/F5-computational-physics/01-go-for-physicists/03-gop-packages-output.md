---
title: Gói, tệp và đồ thị
source: content/F5-computational-physics/01-go-for-physicists/03-gop-packages-output.md
source_hash: "7dfe65c0"
translator: agent
reviewed_by: ""
---

Một mô hình nằm trong một tệp sẽ lớn dần cho tới khi không ai tìm được gì trong đó. Go chia mã thành các gói, và một nhóm gói được biên dịch cùng nhau thành một module. Mục này đặt chuyển động rơi vào một gói, viết một lệnh dùng gói đó, và gửi quỹ đạo rơi ra một tệp mà một chương trình vẽ đồ thị đọc được.

## Module và gói

Một module là một thư mục có tệp `go.mod` ở cấp trên cùng. Lệnh `go mod init example.com/fallsim` tạo ra một module, và tệp này ghi tên module cùng phiên bản Go:

```text
module example.com/fallsim

go 1.26
```

Các chương trình của cuốn sách này dùng chung module `github.com/tamnd/physics3-handbook/examples`, trong thư mục `examples/` của bộ sách. Mỗi thư mục bên dưới cấp trên cùng là một gói, và mọi tệp trong đó bắt đầu bằng dòng `package` cùng một cái tên, theo lệ là tên của thư mục. Một lệnh dùng tên `main`. @fig:gop-module cho thấy phần cây thư mục mà chương này dùng.

::: figure fig:gop-module {fig=f5-01-module width=1}
Các thư mục của module của cuốn sách mà Chương 1 dùng. Tệp `go.mod` ở cấp trên cùng ghi tên module. Thư mục `F5/fall` là một gói, với mã trong `fall.go` và các phép kiểm thử trong `fall_test.go`. Thư mục `F5/fallcsv` là một lệnh, một gói `main`, nhập `fall` theo đường dẫn đầy đủ. Các mũi tên đi từ lệnh và các phép kiểm thử tới gói mà chúng dùng.
:::

Một gói `main` tạo ra một chương trình chạy được. Mọi gói khác là thư viện cho mã khác. Gói `fall` xuất các tên bắt đầu bằng chữ hoa: `FallTime`, `Land`, `Path`, `State` và hai lỗi. Một gói khác nhập nó theo đường dẫn `github.com/tamnd/physics3-handbook/examples/F5/fall`, và gọi `fall.Path`. Một tên viết thường, như hàm `write` dưới đây, ở lại bên trong gói của nó.

## Lỗi là giá trị

`Path` không thể tính từng bước một chuyển động rơi với bước bằng không hay độ cao âm. Nhiều ngôn ngữ sẽ ném ra một ngoại lệ làm chương trình dừng ở một chỗ xa nguyên nhân. Thay vào đó, một hàm Go trả về một lỗi dưới dạng giá trị thứ hai, và nơi gọi hàm quyết định phải làm gì. Gói khai báo các lỗi của nó một lần:

```go file=examples/F5/fall/fall.go region=errors
// The errors of Path.
var (
    ErrStep   = errors.New("fall: the time step must be positive")
    ErrHeight = errors.New("fall: the height must not be negative")
)
```

`Path` trả về `nil, ErrStep` khi bước sai, trong đó `nil` là slice rỗng. Khi mọi thứ ổn, nó trả về slice và lỗi `nil`, nghĩa là không có lỗi. Nơi gọi hàm viết `if err != nil` ngay sau lời gọi. Khi đó một lỗi được báo ngay tại chỗ nó xảy ra, với một thông báo nói điều gì sai.

## Một lệnh ghi CSV

Lệnh `fallcsv` ghi quỹ đạo rơi dưới dạng các giá trị phân cách bằng dấu phẩy, mỗi dòng một trạng thái. Hàm `write` của nó làm việc đó:

```go file=examples/F5/fallcsv/fallcsv.go region=write
func write(w io.Writer, h, g, dt float64) error {
    path, err := fall.Path(h, g, dt)
    if err != nil {
        return err
    }
    fmt.Fprintln(w, "t_s,y_m,v_m_per_s")
    for _, s := range path {
        fmt.Fprintf(w, "%.4f,%.6f,%.6f\n", s.T, s.Y, s.V)
    }
    return nil
}
```

Dòng đầu tiên của tệp ghi tên các cột cùng đơn vị của chúng, `t_s` cho thời gian tính bằng giây, và cứ thế. Một tệp có các cột không ghi đơn vị là lỗi của tàu Mars Climate Orbiter đang chờ xảy ra. Vòng lặp `for _, s := range path` lần lượt đi qua từng trạng thái của slice. Đối số `w` là một `io.Writer`, bất cứ thứ gì nhận byte: màn hình, một tệp, hoặc trong một phép kiểm thử, một bộ đệm trong bộ nhớ.

Hàm `main` đọc độ cao, bước và trường từ các cờ trên dòng lệnh:

```go file=examples/F5/fallcsv/fallcsv.go region=main
func main() {
    h := flag.Float64("h", 20, "the height of the drop in m")
    dt := flag.Float64("dt", 0.1, "the time step in s")
    g := flag.Float64("g", 9.80665, "the acceleration of free fall in m/s²")
    flag.Parse()
    if err := write(os.Stdout, *h, *g, *dt); err != nil {
        log.Fatal(err)
    }
}
```

`flag.Float64` trả về một con trỏ tới giá trị, nên chương trình đọc nó dưới dạng `*h`. Hàm `log.Fatal` in lỗi kèm thời gian và dừng chương trình với một mã thoát khác không, mà một kịch bản lệnh có thể kiểm tra. Trong thư mục `examples/`, dòng `go run ./F5/fallcsv -h 20 -dt 0.1 > fall.csv` ghi một tệp 23 dòng: dòng tiêu đề và 22 trạng thái. Tệp bắt đầu và kết thúc như sau:

```text
t_s,y_m,v_m_per_s
0.0000,20.000000,0.000000
0.1000,20.000000,-0.980665
0.2000,19.901933,-1.961330
...
2.0000,1.367365,-19.613300
2.1000,-0.593965,-20.593965
```

Độ cao không đổi trong bước đầu tiên, vì quả bóng bắt đầu từ trạng thái nghỉ và vận tốc cũ làm nó dịch chuyển. Dòng cuối nằm dưới mặt đất, như `Path` đã hứa. Với `-dt -1`, lệnh in ra `fall: the time step must be positive` và thoát với mã 1.

## Đồ thị từ tệp

Mọi công cụ vẽ đồ thị đều đọc được một tệp như vậy: một bảng tính, Python với matplotlib, hoặc gnuplot. @fig:gop-csv vẽ hai cột theo thời gian, cùng với các đường chính xác của @eq:free-fall-equations. Hãy tách chương trình tính toán khỏi chương trình vẽ. Khi đó có thể vẽ lại đồ thị mà không phải chạy lại mô hình, và tệp là bản ghi những gì mô hình đã cho.

::: figure fig:gop-csv {fig=f5-01-csv width=1}
Tệp do `fallcsv` ghi cho một lần thả từ 20 m với bước 0,1 s, được vẽ thành đồ thị. (a) Độ cao của 22 trạng thái (chấm) theo thời gian, cùng parabol chính xác (màu nhấn). Các chấm nằm phía trên parabol, cao hơn 0,98 m tại 2,0 s. (b) Vận tốc của các trạng thái theo thời gian (chấm), cùng đường chính xác $v = -gt$ (màu nhấn). Các chấm nằm trên đường thẳng, vì vận tốc của các bước là chính xác tại các thời điểm lưới. Trạng thái cuối, tại 2,1 s, nằm dưới mặt đất.
:::

::: check chk:gop-packages
1. Gói khác có thể dùng tên nào trong các tên sau: `Path`, `write`, `ErrStep`, `State`, `main`?
2. `fallcsv` in ra gì với `-h 0 -dt 0.1`? Tệp chứa bao nhiêu trạng thái?
3. Vì sao dòng tiêu đề ghi `y_m` mà không ghi `y`?
:::

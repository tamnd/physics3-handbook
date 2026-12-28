---
title: "Thực hành: các sự kiện bốn lepton"
source: content/F6-data-analysis-for-physicists/01-probability-for-data/06-prb-cms-lab.md
source_hash: "ed0d94af"
translator: agent:m1ch08
reviewed_by: ""
---

Mọi con số về các sự kiện CMS trong chương này đều đến từ một tệp, bản trích của bộ dữ liệu. Bài thực hành này bắt đầu từ sáu tệp mà CMS đã công bố. Bạn đọc chúng bằng chương trình Go của chính mình, dựng lại từng khối lượng từ các lepton, và đếm lại cửa sổ và các dải biên. Nếu số đếm của bạn khác với sách, một trong hai bên đã nhầm, và bạn có thể tìm ra bên nào.

::: lab lab:prb-cms (Các sự kiện bốn lepton trong Go) {kind=data data=cms-higgs4l}
*Mục tiêu.* Đọc sáu tệp CSV của dữ liệu mở CMS bằng Go. Dựng lại khối lượng bốn lepton của mỗi sự kiện theo @eq:prb-mass, chính xác tới 0,01 GeV. Vẽ phổ theo các khoảng 3 GeV, rồi đếm cửa sổ từ 121 đến 130 GeV và các dải biên từ 103 đến 118 và từ 133 đến 148 GeV.

*Dụng cụ.* Một máy tính có Go, Python 3 và kết nối mạng. Các tệp của bản ghi 5200 trên Cổng Dữ liệu Mở của CERN, theo giấy phép CC0 [@mccauley2019], tổng cộng dưới 100 kB.

*Các bước.*

1. Tạo một thư mục rỗng `raw` rồi chạy `python fetch.py --raw raw` trong `data/F6/cms-higgs4l`. Lệnh này tải về `4mu_2011.csv`, `4mu_2012.csv`, `4e_2011.csv`, `4e_2012.csv`, `2e2mu_2011.csv` và `2e2mu_2012.csv`, rồi kiểm tra tổng SHA-256 của chúng.
2. Mở một tệp trong trình soạn thảo văn bản. Tìm các cột `E1`, `px1`, `py1` và `pz1` của lepton thứ nhất, và cột `M`.
3. Viết một hàm đọc một tệp vào một slice các sự kiện, mỗi sự kiện có bốn lepton. Tìm mỗi cột theo tên của nó trong dòng tiêu đề, không theo vị trí.
4. Viết một phép kiểm thử đọc sáu tệp và kiểm tra rằng có tổng cộng 278 sự kiện.
5. Dựng lại khối lượng của mỗi sự kiện từ bốn lepton của nó. Kiểm thử rằng nó khớp với `M` trong phạm vi 0,01 GeV ở mọi sự kiện.
6. Đếm các khối lượng theo các khoảng 3 GeV từ 70 đến 181 GeV. In mỗi khoảng trên một dòng, với một dấu cho mỗi sự kiện.
7. Đếm các sự kiện từ 121 đến 130 GeV và trong hai dải biên. Tính $b$, $u(b)$ và đuôi $P(k \ge N \mid b)$ bằng gói `counts`.
:::

## Đọc các tệp

Hàm `Read` của gói `fourlep` là một lời giải cho bước 3. Nó tìm các cột theo tên. Vì vậy nó đọc được cả sáu tệp gốc lẫn bản trích, dù bản trích có thêm hai cột ở đầu:

```go file=examples/F6/fourlep/fourlep.go region=read
// Read returns the events of a CSV file of record 5200 of the CERN Open
// Data Portal, or of the extract events.csv, which has the same columns.
func Read(path string) ([]Event, error) {
    f, err := os.Open(path)
    if err != nil {
        return nil, err
    }
    defer f.Close()
    rows, err := csv.NewReader(f).ReadAll()
    if err != nil {
        return nil, err
    }
    col := map[string]int{}
    for i, name := range rows[0] {
        col[name] = i
    }
    var evs []Event
    for _, r := range rows[1:] {
        num := func(name string) float64 {
            i, ok := col[name]
            if !ok {
                if err == nil {
                    err = fmt.Errorf("%s: no column %s", path, name)
                }
                return 0
            }
            v, e := strconv.ParseFloat(r[i], 64)
            if e != nil && err == nil {
                err = fmt.Errorf("%s: column %s: %w", path, name, e)
            }
            return v
        }
        ev := Event{Run: int64(num("Run")), Number: int64(num("Event")), M: num("M")}
        for i := range ev.Leptons {
            s := strconv.Itoa(i + 1)
            ev.Leptons[i] = Lepton{int(num("PID" + s)), num("E" + s), num("px" + s), num("py" + s), num("pz" + s)}
        }
        if err != nil {
            return nil, err
        }
        evs = append(evs, ev)
    }
    return evs, nil
}
```

Một lỗi ở bất kì con số nào cũng dừng việc đọc, với tên tệp và tên cột trong thông báo. Thiếu một cột cũng vậy. Nếu không có bước kiểm tra ấy, map sẽ trả về vị trí 0, và chương trình đọc cột đầu tiên thay cho cột bị thiếu mà không báo lỗi nào.

Biểu đồ tần số và các số đếm chỉ cần vài dòng mỗi thứ:

```go file=examples/F6/fourlep/fourlep.go region=hist
// Hist counts the masses in n bins of the width w from lo.
func Hist(m []float64, lo, w float64, n int) []int {
    h := make([]int, n)
    for _, v := range m {
        if i := int(math.Floor((v - lo) / w)); i >= 0 && i < n {
            h[i]++
        }
    }
    return h
}

// Count returns the number of masses with lo <= m < hi.
func Count(m []float64, lo, hi float64) int {
    n := 0
    for _, v := range m {
        if lo <= v && v < hi {
            n++
        }
    }
    return n
}
```

Một khoảng chứa cận dưới của nó nhưng không chứa cận trên, nên một sự kiện ở 130,00 GeV nằm ngoài cửa sổ. Hãy dùng cùng một quy tắc ở mọi nơi, nếu không một số đếm có thể lệch đi một giữa hai chương trình.

## Bạn sẽ thấy gì

Phép kiểm thử `TestCMS` của gói làm các bước 4 đến 7. Cả 278 khối lượng khớp với `M` trong phạm vi 0,01 GeV. Từ 70 đến 181 GeV có 102 sự kiện. Cửa sổ chứa 12, các dải biên chứa 3 và 11, nên $b = 14 \times 9/30 = 4.2$. Đuôi là 0,00137, như trong @ex:prb-tail. Các khoảng 2 GeV từ 80 đến 100 GeV cho thấy đỉnh Z của @fig:prb-z-peak. Chúng chứa 0, 0, 3, 7, 8, 13, 7, 4, 5 và 0 sự kiện.

::: figure fig:prb-lab-spectrum {fig=f6-01-lab-spectrum width=1 interactive=prb-sidebands}
112 sự kiện từ 64 đến 187 GeV, với khối lượng dựng lại từ năng lượng và động lượng, theo các khoảng 3 GeV. Cửa sổ từ 121 đến 130 GeV tô màu nhấn, các dải biên từ 103 đến 118 GeV và từ 133 đến 148 GeV tô xám. Cửa sổ chứa 12 sự kiện và các dải biên chứa 14, cho phông 4,2 và đuôi 0,00137.
:::

@fig:prb-lab-spectrum là phổ mà chương trình của bạn sẽ vẽ ra. Trong hình động, bạn dịch chuyển cửa sổ và các dải biên. Các thanh trượt đặt tâm và độ rộng của cửa sổ, khe hở giữa cửa sổ và các dải biên, và độ rộng của mỗi dải biên. Hình cho $N$, $N_\mathrm{sb}$, $b$ kèm độ bất định, và đuôi ở mỗi cách đặt. Hãy thử bốn cách sau. Một cửa sổ 3 GeV ở tâm chứa khoảng có 7 sự kiện trên phông 1,4. Một cửa sổ 15 GeV chứa 15 sự kiện trên phông 9, với đuôi 0,041. Các dải biên 5 GeV chỉ chứa 2 sự kiện, và đuôi $4.6 \times 10^{-7}$ dựa trên gần như không có gì. Các dải biên 25 GeV chạm tới đỉnh Z ở bên trái, và phông tăng lên 5,94.

## Khi nào nó thất bại

Các khối lượng dựng lại khớp với `M` vì cả hai đều tính từ cùng những con số đã làm tròn trong tệp. Điều đó kiểm tra chương trình của bạn, không kiểm tra máy dò. Các tệp chỉ giữ những sự kiện đã qua phép chọn của ví dụ phân tích. Bản ghi cảnh báo rằng chúng "are not suitable for a full physics analysis", tức không phù hợp cho một phép phân tích vật lí đầy đủ [@mccauley2019]. Các số đếm của chương này dạy phương pháp. Chúng không lặp lại phát hiện, vốn đã dùng nhiều thông tin hơn hẳn về mỗi sự kiện [@chatrchyan2012].

::: check chk:prb-lab
1. Vì sao một chương trình nên tìm một cột theo tên chứ không theo vị trí?
2. Một sự kiện có $m_{4\ell} = 121.00$ GeV. Với quy tắc của `Count`, nó có nằm trong cửa sổ từ 121 đến 130 GeV không? Còn một sự kiện ở 130,00 GeV?
3. Các dải biên rộng 18 GeV mỗi bên, ở hai bên cửa sổ 9 GeV, chứa 18 sự kiện. $b$ bằng bao nhiêu?
:::

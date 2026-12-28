---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/02-likelihood/summary.md
source_hash: "5309a503"
translator: agent:m1ch08
reviewed_by: ""
---

- Hàm hợp lí $L(\theta)$ là xác suất của dữ liệu, đọc như một hàm của tham số trong khi dữ liệu giữ cố định. Với các sự kiện độc lập, nó là tích của các mật độ. Chương trình làm việc với tổng $\ln L$, vì tổng không bị tràn dưới.
- Hàm hợp lí không phải là xác suất của tham số. Diện tích dưới nó thay đổi khi ta đổi tham số, và chỉ tỉ số giữa các giá trị của nó mới có ý nghĩa.
- Ước lượng hợp lí cực đại $\hat\theta$ làm cho $L$ lớn nhất. Ở đó hàm điểm $S = \mathrm{d}\ln L/\mathrm{d}\theta$ bằng không và độ dốc của nó âm. Với một số đếm, ước lượng là chính số đếm, còn với các thời gian phân rã, nó là trung bình của chúng.
- Khi không công thức nào cho nghiệm của hàm điểm, phương pháp Newton tìm ra nó từ một điểm xuất phát mà các sự kiện ở xa hầu như không làm dịch chuyển, như trung vị. Từ một điểm xuất phát kém, nó có thể chạy mất, nên cuối cùng hãy kiểm tra $S$ và $S'$.
- Với sai số Gauss, $-2\ln L$ bằng khi bình phương cộng một hằng số. Bình phương tối thiểu là một phép hợp lí cực đại, và chỉ đúng khi sai số là Gauss.
- Với các khoảng có ít số đếm, hãy khớp bằng hàm hợp lí Poisson. Ở đó khi bình phương Neyman và Pearson đều lệch, và độ lệch không giảm khi thêm khoảng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$ | một tham số của mô hình | @sec:lik-function |
| $L(\theta)$ | hàm hợp lí: xác suất của dữ liệu như một hàm của $\theta$ | @sec:lik-function |
| $f(x \mid \theta)$ | mật độ của một giá trị $x$ khi tham số là $\theta$ | @sec:lik-function |
| $\tau$ | thời gian sống trung bình của một phân rã | @sec:lik-function |
| $t_i$ | thời điểm phân rã của sự kiện $i$ | @sec:lik-function |
| $M$ | khối lượng tại tâm của một đỉnh | @sec:lik-function |
| $m_i$ | khối lượng của sự kiện $i$ | @sec:lik-function |
| $\hat\theta$ | ước lượng hợp lí cực đại của $\theta$ | @sec:lik-maximum |
| $S(\theta)$ | hàm điểm, đạo hàm của $\ln L$ theo $\theta$ | @sec:lik-maximum |
| $\Gamma$ | độ rộng toàn phần của một đỉnh Breit-Wigner | @sec:lik-maximum |
| $\chi^2(\theta)$ | khi bình phương, tổng bình phương các phần dư tính theo đơn vị độ bất định của chúng | @sec:lik-least-squares |
| $b$ | một mức phẳng: số đếm kì vọng trong mỗi khoảng | @sec:lik-least-squares |

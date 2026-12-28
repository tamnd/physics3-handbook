---
title: Tóm tắt
source: content/F6-data-analysis-for-physicists/02-likelihood/summary.md
source_hash: "af4f4ccb"
translator: agent:m1ch08
reviewed_by: ""
---

- Hàm hợp lí $L(\theta)$ là xác suất của dữ liệu, đọc như một hàm của tham số trong khi dữ liệu giữ cố định. Với các sự kiện độc lập, nó là tích của các mật độ. Chương trình làm việc với tổng $\ln L$, vì tổng không bị tràn dưới.
- Hàm hợp lí không phải là xác suất của tham số. Diện tích dưới nó thay đổi khi ta đổi tham số, và chỉ tỉ số giữa các giá trị của nó mới có ý nghĩa.
- Ước lượng hợp lí cực đại $\hat\theta$ làm cho $L$ lớn nhất. Ở đó hàm điểm $S = \mathrm{d}\ln L/\mathrm{d}\theta$ bằng không và độ dốc của nó âm. Với một số đếm, ước lượng là chính số đếm, còn với các thời gian phân rã, nó là trung bình của chúng.
- Khi không công thức nào cho nghiệm của hàm điểm, phương pháp Newton tìm ra nó từ một điểm xuất phát mà các sự kiện ở xa hầu như không làm dịch chuyển, như trung vị. Từ một điểm xuất phát kém, nó có thể chạy mất, nên cuối cùng hãy kiểm tra $S$ và $S'$.
- Với sai số Gauss, $-2\ln L$ bằng khi bình phương cộng một hằng số. Bình phương tối thiểu là một phép hợp lí cực đại, và chỉ đúng khi sai số là Gauss.
- Với các khoảng có ít số đếm, hãy khớp bằng hàm hợp lí Poisson. Ở đó khi bình phương Neyman và Pearson đều lệch, và độ lệch không giảm khi thêm khoảng.
- Phép khớp không chia khoảng dùng mỗi sự kiện một lần: $\ln L$ là tổng các $\ln f(m_i \mid \theta)$. Chia khoảng làm mất thông tin, và kết quả theo khoảng dịch chuyển theo độ rộng khoảng. Mật độ phải có diện tích 1 trên miền với mọi giá trị của tham số.
- Gần đỉnh, $\ln L$ là một parabol, và độ cong của nó cho $\hat\sigma$. Khoảng hợp lí gồm mọi $\theta$ mà tại đó $\ln L$ còn cách đỉnh không quá $1/2$. Nó không nhất thiết đối xứng, và không thay đổi khi đổi tên tham số.
- Khi mô hình có độ phân giải, đỉnh Z của 47 sự kiện cho 90,63 GeV, thấp hơn khối lượng của Z 1,2 độ lệch chuẩn. Điều đó không đáng ngạc nhiên.
- Dữ liệu mô phỏng kiểm tra một phép khớp. Các độ lệch chuẩn hoá cần có trung bình 0 và độ lệch chuẩn 1, và một khoảng cần phủ giá trị thật trong 68 phần trăm số bộ. Với ít sự kiện, không điều nào đúng hẳn, và một phép khớp bị lạc hiện ra như một độ lệch chuẩn hoá rất xa.
- 28 sự kiện CMS đặt đỉnh ở $124.6^{+1.4}_{-1.3}$ GeV. Độ rộng giả định của đỉnh làm nó dịch nhiều hơn miền khớp.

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
| $s$ | phần sự kiện thuộc về đỉnh | @sec:lik-binned-unbinned |
| $A(M)$ | diện tích phần đỉnh Gauss nằm trong miền khớp | @sec:lik-binned-unbinned |
| $\hat\sigma$ | độ bất định của $\hat\theta$ từ độ cong của $\ln L$ | @sec:lik-intervals |
| $\lambda$ | tốc độ phân rã, $1/\tau$ | @sec:lik-intervals |
| $I(\theta)$ | thông tin Fisher, độ cong trung bình của $\ln L$ | @sec:lik-intervals |

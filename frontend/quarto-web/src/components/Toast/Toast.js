import './Toast.css';

const Toast = ({ text, type }) => {

    const icon =
        type === "error"
            ? "bi-x-circle-fill"
            : type === "success"
                ? "bi-trophy-fill"
                : "bi-info-circle-fill";

    return (
        <div className={`toast toast-${type}`}>

            <i className={`bi ${icon}`}></i>

            <span>{text}</span>

        </div>
    );
};

export default Toast;
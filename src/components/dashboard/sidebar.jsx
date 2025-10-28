import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  FiActivity,
  FiChevronDown,
  FiChevronsRight,
  FiHome,
  FiTrendingUp,
  FiBookOpen,
  FiCoffee,
  FiSmile,
  FiGift,
  FiPlus,
  FiMessageSquare,
} from "react-icons/fi";
import { motion } from "framer-motion";
import NewMoodScannerModal from "../modals/NewMoodScannerModal";

const Sidebar = ({ open = true, setOpen }) => {
  const [selected, setSelected] = useState("Dashboard");
  const [isMoodModalOpen, setIsMoodModalOpen] = useState(false);
  const navigate = useNavigate();

  return (
    <>
      <motion.nav
        layout
        className="fixed left-0 top-0 h-screen shrink-0 border-r border-slate-300 bg-white p-2 flex flex-col"
        style={{
          width: open ? "256px" : "fit-content",
        }}
      >
      <TitleSection open={open} navigate={navigate} />

      <div className="flex-1 space-y-1">
        <Option
          Icon={FiHome}
          title="Dashboard"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiTrendingUp}
          title="Insight"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiBookOpen}
          title="Wellness Journal"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiCoffee}
          title="Meal Tracking"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiSmile}
          title="JoyMood"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiActivity}
          title="Activities"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiGift}
          title="Rewards"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <Option
          Icon={FiMessageSquare}
          title="Community"
          selected={selected}
          setSelected={setSelected}
          open={open}
          navigate={navigate}
        />
        <ToggleClose open={open} setOpen={setOpen} />
      </div>

      <QuickActions
        open={open}
        navigate={navigate}
        setIsMoodModalOpen={setIsMoodModalOpen}
      />
    </motion.nav>

    <NewMoodScannerModal
      isOpen={isMoodModalOpen}
      onClose={() => setIsMoodModalOpen(false)}
    />
  </>
  );
};

export default Sidebar;

const Option = ({ Icon, title, selected, setSelected, open, notifs, navigate }) => {
  const handleClick = () => {
    setSelected(title);
    if (navigate) {
      navigate(`/${title.toLowerCase().replace(" ", "")}`);
    }
  };

  return (
    <motion.button
      layout
      onClick={handleClick}
      className={`relative flex h-10 w-full items-center rounded-md transition-colors ${selected === title ? "bg-indigo-100 text-indigo-800" : "text-slate-500 hover:bg-slate-100"}`}
    >
      <motion.div
        layout
        className="grid h-full w-10 place-content-center text-lg"
      >
        <Icon />
      </motion.div>
      {open && (
        <motion.span
          layout
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.125 }}
          className="text-xs font-medium"
        >
          {title}
        </motion.span>
      )}

      {notifs && open && (
        <motion.span
          initial={{ scale: 0, opacity: 0 }}
          animate={{
            opacity: 1,
            scale: 1,
          }}
          style={{ y: "-50%" }}
          transition={{ delay: 0.5 }}
          className="absolute right-2 top-1/2 size-4 rounded bg-indigo-500 text-xs text-white"
        >
          {notifs}
        </motion.span>
      )}
    </motion.button>
  );
};

const TitleSection = ({ open, navigate }) => {
  return (
    <div className="mb-3 pb-3">
      <div 
        className="flex cursor-pointer items-center justify-between rounded-md transition-colors hover:bg-slate-100 p-2 mb-2"
        onClick={() => navigate('/')}
      >
        <div className="flex items-center gap-2">
          <Logo />
          {open && (
            <motion.div
              layout
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.125 }}
            >
              <span className="block text-sm font-semibold text-slate-800">KawKaw Track</span>
              <span className="block text-xs text-slate-500">Health Dashboard</span>
            </motion.div>
          )}
        </div>
        {open && <FiChevronDown className="mr-2 text-slate-400" />}
      </div>
    </div>
  );
};

const Logo = () => {
  return (
    <motion.div
      layout
      className="grid size-10 shrink-0 place-content-center rounded-xl bg-gradient-to-br from-indigo-500 to-violet-500"
    >
      <span className="text-white text-lg font-bold">K</span>
    </motion.div>
  );
};

const QuickActions = ({ open, navigate, setIsMoodModalOpen }) => {
  const [actionsOpen, setActionsOpen] = useState(false);

  return (
    <div className="my-3">
      <motion.button
        layout
        onClick={() => setActionsOpen((pv) => !pv)}
        className="relative flex h-10 w-full items-center rounded-md transition-colors text-slate-500 hover:bg-slate-100"
      >
        <motion.div
          layout
          className="grid h-full w-10 place-content-center text-lg"
        >
          <FiPlus />
        </motion.div>
        {open && (
          <motion.span
            layout
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.125 }}
            className="text-xs font-medium"
          >
            Quick Action
          </motion.span>
        )}
        {open && (
          <FiChevronDown
            className={`mr-2 text-slate-400 transition-transform ${
              actionsOpen && "rotate-180"
            }`}
          />
        )}
      </motion.button>
      {actionsOpen && open && (
        <motion.div
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className="pl-4 pt-2"
        >
          <div className="flex flex-col space-y-1">
            <button
              onClick={() => navigate("/logmeal")}
              className="flex h-8 w-full items-center rounded-md px-2 text-xs text-slate-500 hover:bg-slate-100"
            >
              Log Meal
            </button>
            <button
              onClick={() => setIsMoodModalOpen(true)}
              className="flex h-8 w-full items-center rounded-md px-2 text-xs text-slate-500 hover:bg-slate-100"
            >
              Log Mood
            </button>
          </div>
        </motion.div>
      )}
    </div>
  );
};

const ToggleClose = ({ open, setOpen }) => {
  return (
    <motion.button
      layout
      onClick={() => setOpen((pv) => !pv)}
      className="relative flex h-10 w-full items-center rounded-md transition-colors text-slate-500 hover:bg-slate-100 mt-2"
    >
      <motion.div
        layout
        className="grid h-full w-10 place-content-center text-lg"
      >
        <FiChevronsRight
          className={`transition-transform ${open && "rotate-180"}`}
        />
      </motion.div>
      {open && (
        <motion.span
          layout
          initial={{ opacity: 0, y: 12 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.125 }}
          className="text-xs font-medium"
        >
          Hide
        </motion.span>
      )}
    </motion.button>
  );
};